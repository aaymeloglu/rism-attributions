"""Step 3: join hand verdicts with lead evidence into data/attributions.json (what the site shows).

    python tools/export.py

One entry per anonymous source with at least one lead. Each lead carries the hand verdict,
attribution status, prior documentation and note from data/verdicts.csv, the automatic
catalogue flags from tools/leads.py, and every encoded incipit of the anonymous copy paired
with its best-matching incipit among the composer's copies (with the Plaine & Easie code of
both, so the site can render them side by side). Also writes data/anonymous_concordances.json.
Reads RISM through the local cache; needs the network only for records not yet cached.
"""
import csv
import json
import re
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import context  # noqa: E402
import rism  # noqa: E402
from leads import matches  # noqa: E402
from pae import anchored, dedup, pitches, sim  # noqa: E402

VERDICTS = ["confirmed", "probable", "unresolved", "rejected"]
SHOWN = {"confirmed", "probable", "unresolved"}


def pae(inc):
    return {k: inc[k] for k in ("clef", "keysig", "timesig", "data")}


def reviewed_incipits():
    """data/reviewed_incipits.csv: hand or blind review of single incipit pairs. It overrides the
    automatic count in both directions: pitch-contour matching misses a copy encoded without its
    key signature and cannot see rhythm."""
    out = {}
    with open("data/reviewed_incipits.csv") as f:
        for r in csv.DictReader(f):
            out[(r["anon_id"], r["composer"], r["incipit"])] = r
    return out


REVIEWED = None


def rejected_witnesses():
    """data/rejected_witnesses.csv: automatic witnesses found on review to be other music."""
    with open("data/rejected_witnesses.csv") as f:
        return {(r["anon_id"], r["source"]) for r in csv.DictReader(f)}


REJECTED = None
# An automatic witness counts as another agreeing copy with eight agreeing pitches, as many as the shown
# match, or agreement through the last note of its own incipit (a short encoding). Pitch contour cannot see
# rhythm, so a short witness can still be other music: those found on review are in
# data/rejected_witnesses.csv (a six-note opening of the KV 204 symphony had been counted for KV 376).
WITNESS_MIN = 8


def witness_counts(w, shown_overlap):
    if w["overlap"] >= min(WITNESS_MIN, shown_overlap):
        return True
    ci = next(x for x in rism.incipits(rism.source(w["source"])) if x["inc"] == w["source_inc"])
    return any(w["overlap"] >= len(dedup(pitches(ci["data"], ci["keysig"], g))) for g in (False, True))


def holdings(src):
    """What a record counts as among agreeing copies: a manuscript by 'library (siglum), shelfmark', so
    several records of one manuscript count once; a print once per edition (its RISM record), however
    many libraries hold it. A record's label ends in a shelfmark for a manuscript, but in 'Print' or a
    catalogue number for some records, so the label is used only when it starts with a library siglum."""
    items = (src.get("exemplars") or {}).get("items", [])
    if any(h.get("holdingType") == "rism:PrintHolding" for h in items) or rism.label(src).rstrip().endswith("Print"):
        return {"print, RISM " + rism.rid(src["id"])}
    out = {((h.get("label") or {}).get("none") or [""])[0] for h in items} - {""}
    if out:
        return out
    tail = rism.label(src).split(";")[-1].strip()
    if re.match(r"[A-Z]{1,3}-[A-Za-z]+\b", tail):
        return {tail}
    return {"RISM " + rism.rid(src["id"])}


def lead_detail(anon_src, lead):
    global REVIEWED, REJECTED
    if REJECTED is None:
        REJECTED = rejected_witnesses()
    if REVIEWED is None:
        REVIEWED = reviewed_incipits()
    anon = {i["inc"]: i for i in rism.incipits(anon_src)}
    pairs = []
    for m in lead["incipits"]:
        a = anon[m["inc"]]
        pair = {"incipit": m["inc"], "voice": a["voice"], "text": a["text"], "anon": pae(a), "notes": m["notes"],
                "overlap": m["overlap"], "from_start": m["agree"], "counts": bool(m["source"] and matches(m))}
        if m["source"] and m["overlap"] >= 5:
            ci = {x["inc"]: x for x in rism.incipits(rism.source(m["source"]))}[m["source_inc"]]
            pair["match"] = {"source": m["source"], "incipit": m["source_inc"], "voice": ci["voice"], "text": ci["text"],
                             "offset": m["offset"], "first": m["source_first"], **pae(ci)}
            pair["witnesses"] = m.get("witnesses", [])
        rv = REVIEWED.get((lead["anon"], lead["composer"], m["inc"]))
        if rv:
            pair["review"] = {"outcome": rv["outcome"], "by": rv["review"], "note": rv["note"]}
            pair["counts"] = rv["outcome"] == "same"
            if rv["source"] and (not pair.get("match") or pair["match"]["source"] != rv["source"]
                                 or pair["match"]["incipit"] != rv["source_incipit"]):
                cincs = rism.incipits(rism.source(rv["source"]))
                k = next(n for n, x in enumerate(cincs) if x["inc"] == rv["source_incipit"])
                ci = cincs[k]
                # As leads.compare: grace notes dropped and kept, the better reading wins.
                best = max((anchored(pitches(a["data"], a["keysig"], g), pitches(ci["data"], ci["keysig"], g)), g) for g in (False, True))
                (n, i, j), g = best
                pair["overlap"] = n
                pair["from_start"] = sim(pitches(a["data"], a["keysig"], g), pitches(ci["data"], ci["keysig"], g))
                pair["match"] = {"source": rv["source"], "incipit": rv["source_incipit"], "voice": ci["voice"], "text": ci["text"],
                                 "offset": [i, j], "first": k == 0, **pae(ci)}
                pair.pop("witnesses", None)
        pairs.append(pair)
    matched = [p["incipit"] for p in pairs if p["counts"]]
    # Attributed copies known to agree on a counted incipit: the shown match, the automatic
    # witnesses (leads.py keeps at most eight per incipit) and reviewed pairs. A lower bound.
    copies = sorted({p["match"]["source"] for p in pairs if p["counts"] and p.get("match")}
                    | {w["source"] for p in pairs if p["counts"] for w in p.get("witnesses", [])
                       if w.get("eligible") and witness_counts(w, p["overlap"])
                       and (lead["anon"], w["source"]) not in REJECTED}
                    | {r["source"] for (a_, c_, _), r in REVIEWED.items()
                       if a_ == lead["anon"] and c_ == lead["composer"] and r["outcome"] == "same" and r["source"]})
    # Several RISM records can describe one manuscript (items of a collection, or a duplicate
    # record): count distinct shelfmarks.
    manuscripts = sorted({h for c in copies for h in holdings(rism.source(c))})
    return {"incipits": pairs, "incipits_matched": matched, "agreeing_copies": copies, "agreeing_manuscripts": manuscripts,
            "sources": [{"id": cid, "label": rism.label(rism.source(cid))} for cid in lead["sources"][:12]
                        if (lead["anon"], cid) not in REJECTED]}


def concordance_candidates():
    """Anonymous sources whose incipits agree with another anonymous source's on two or more
    incipits with different RISM numbers (at least eight agreeing pitches each, both matched from
    the start) and Anonymus as the main creator of both records. These are candidates: each needs
    a verdict in data/concordance_verdicts.csv before the site presents it as a concordance."""
    pairs = {}
    for slug in sorted(os.listdir("runs")):
        path = f"runs/{slug}/results.json"
        if not os.path.exists(path):
            continue
        with open(path) as f:
            results = json.load(f)
        for r in results:
            for c in r["candidates"]:
                if c["composer"] != "Anonymus":
                    continue
                key = tuple(sorted((r["id"], c["id"])))
                if key in pairs:
                    continue
                a, b = rism.source(key[0]), rism.source(key[1])
                if not (context.anonymous_creator(a) and context.anonymous_creator(b)):
                    continue
                agree = []
                for x in rism.incipits(a):
                    for y in rism.incipits(b):
                        n, i, j = anchored(pitches(x["data"], x["keysig"]), pitches(y["data"], y["keysig"]))
                        if n >= 8 and i == 0 and j == 0:
                            agree.append({"a": x["inc"], "b": y["inc"], "pitches": n})
                nums_a = {m["a"].split(" ")[0].rsplit(".", 1)[0] for m in agree}
                nums_b = {m["b"].split(" ")[0].rsplit(".", 1)[0] for m in agree}
                if len(nums_a) >= 2 and len(nums_b) >= 2:
                    documented = [t for _, t in context.prior_documentation(key[0], a, [(key[1], b)])]
                    documented += [t for _, t in context.prior_documentation(key[1], b, [(key[0], a)])]
                    pairs[key] = {"a": key[0], "a_label": rism.label(a), "b": key[1], "b_label": rism.label(b),
                                  "incipits": agree, "already_documented": bool(documented)}
    return [pairs[k] for k in sorted(pairs)]


def main():
    with open("data/literature.csv") as f:
        literature = {(r["anon_id"], r["composer"]): r["citation"] for r in csv.DictReader(f)}
    with open("data/rism_updates.csv") as f:
        updates = {r["anon_id"]: r for r in csv.DictReader(f)}
    with open("data/verdicts.csv") as f:
        verdicts = {(r["anon_id"], r["composer"]): r for r in csv.DictReader(f)}
    records = {}
    # A source with leads in several genres keeps the genre of the earliest run (same-day runs by
    # name), and each (source, composer) lead appears once.
    with open("data/genres.json") as f:
        run = {g["slug"]: g.get("run", "9999") for g in json.load(f)}
    slugs = sorted(os.listdir("runs"), key=lambda s: (run.get(s, "9999"), s))
    for slug in slugs:
        path = f"runs/{slug}/leads.json"
        if not os.path.exists(path):
            continue
        with open(path) as f:
            leads = json.load(f)
        for lead in leads:
            v = verdicts.get((lead["anon"], lead["composer"]))
            if v is None:
                sys.exit(f"no verdict for {lead['anon']} / {lead['composer']} in data/verdicts.csv")
            src = rism.source(lead["anon"])
            rec = records.setdefault(lead["anon"], {
                "id": lead["anon"], "genre": slug, "label": rism.label(src),
                "shelfmark": rism.label(src).split(";")[-1].strip(), "leads": [],
                "rism_update": updates.get(lead["anon"], {}).get("now", "")})
            if any(e["composer"] == lead["composer"] for e in rec["leads"]):
                continue
            entry = {"composer": lead["composer"], "identity": v.get("identity", ""), "verdict": v["verdict"], "attribution": v["attribution"],
                     "prior": v["prior"], "note": v["note"], "date": v.get("date", ""), "class": lead["class"],
                     "prior_documentation": lead["prior_documentation"], "attribution_flags": [f for f in lead["attribution_flags"]
                                                           if (lead["anon"], f.split(":")[0]) not in REJECTED],
                     "internal_matches": lead["internal_matches"],
                     "anonymous_record_authorship": lead["anonymous_record_authorship"],
                     "literature": literature.get((lead["anon"], lead["composer"]), "")}
            if v["verdict"] in SHOWN:
                entry.update(lead_detail(src, lead))
            rec["leads"].append(entry)
    for rec in records.values():
        rec["leads"].sort(key=lambda e: VERDICTS.index(e["verdict"]))
        rec["verdict"] = rec["leads"][0]["verdict"]
        # The day the copy was first identified: the earliest of its leading candidates' verdicts.
        rec["identified"] = min((e["date"] for e in rec["leads"] if e["verdict"] == rec["verdict"] and e["date"]),
                                default="") if rec["verdict"] in ("confirmed", "probable") else ""
    out = sorted(records.values(), key=lambda r: (VERDICTS.index(r["verdict"]), r["leads"][0]["composer"], r["id"]))
    with open("data/attributions.json", "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    with open("data/concordance_verdicts.csv") as f:
        cv = {(r["a"], r["b"]): r for r in csv.DictReader(f)}
    conc = []
    for c in concordance_candidates():
        v = cv.get((c["a"], c["b"]))
        conc.append({**c, "verdict": v["verdict"] if v else "unreviewed", "note": v["note"] if v else ""})
    # A pair RISM already links is a verified concordance, not a new one; the site says which.
    with open("data/anonymous_concordances.json", "w") as f:
        json.dump(conc, f, ensure_ascii=False, indent=1)
    counts = {v: sum(1 for r in out if r["verdict"] == v) for v in VERDICTS}
    print(len(out), "records", counts)


if __name__ == "__main__":
    main()
