"""Step 2: turn search hits into graded leads with the evidence a reviewer needs.

    python tools/leads.py symphonies

A lead is one (anonymous source, attributed composer) pair. The search returns, for each
anonymous source, the attributed copies whose openings match; a lead is kept on either of two
conditions.

1. Quick rule, from the search hits alone: the composer's copies match two or more movements, or one
   movement that no other named composer matches, provided two or more of the composer's copies match
   or the search returned at most two hits.
2. Full comparison, for sources the quick rule leaves without a lead (one opening shared by several
   named composers, or a single attributed copy among many hits): every incipit of the anonymous copy
   is compared with all the copies of each named composer. The winner is the composer whose copies
   count the most differently numbered incipits, then the longest agreement, and it must beat the
   runner-up on one of those two. Every other composer (rival) must diverge on at least one of the
   winner's counted incipits: every alignment of five or more agreeing pitches with any of its
   incipits stops before the end of both incipits and at least six pitches short of the winner's
   (rivals that share a stock sequence diverge at nearly the same point). A rival with an alignment
   that runs to the end of either incipit, or with nothing comparable to the winner's incipits (its
   copy may simply not encode that part), makes a tie, and a tie gets no lead. Tier A: the winner
   counts two or more differently numbered incipits; tier B: one. The winner and every rival with a
   counted incipit become leads, marked "rule": "full comparison", so each gets a verdict.
   `--triage <out.json>` writes every source's tier without writing leads.

3. LaRue: for sources with no lead from either condition, a composer that Jan LaRue's Thematic
   Identifier names for the same opening, when the RISM export holds that composer's copy with the
   same opening (tools/larue.py search writes runs/<slug>/larue.json). Marked "rule": "LaRue". A
   composer whose copies the search already returned for that source is skipped: LaRue gives no
   rhythm, so it cannot break a tie the full comparison left.

4. Local search: for sources still without a lead, attributed copies found by searching RISM's
   export locally (tools/local_search.py), in any key or metre, pitch and rhythm agreeing from the
   start, merged with RISM's own results and judged by conditions 1 and 2 on the union; the leads
   that come out are written to runs/<slug>/local.json. Marked "rule": "local search".

Records whose main creator is not Anonymus (RISM also lists records that only cross-reference
Anonymus, e.g. for an interpolated movement) are excluded.

For each incipit (identified by RISM's label and instrument; see compare()) the evidence records the best
pitch agreement with the composer's incipits, both from the start and with one incipit
starting partway into the other (so a part entering after rests still matches), and which of the comparator's movements it matched.
Each lead also carries catalogue context from tools/context.py: whether an attributed copy
already cites the anonymous copy, and whether the attribution is qualified, cross-referenced
to other composers, or a bare surname. Writes runs/<slug>/leads.json. Classes only order the
review; verdicts are made by hand in data/verdicts.csv.
"""
import collections
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(__file__))
import context  # noqa: E402
import rism  # noqa: E402
from pae import anchored, dedup, figuration, intervals, pitches, sim  # noqa: E402

CATNO = re.compile(r"\b(Hob|RV|MH|KV|WoO|BWV|LaRue|ZakP|MurR|SmWV|LeeB|GraunWV|CSWV)\b")


MAX_FIGURATION = 0.5


def matches(m):
    """Does one incipit comparison count as the same music? Eight agreeing pitches, or six covering
    nearly all of a short incipit, and the agreeing stretch must not be mostly broken-chord
    or tremolo figuration (see pae.figuration)."""
    n = m["overlap"]
    if m.get("figuration", 0) > MAX_FIGURATION:
        return False
    return n >= 8 or (n >= 6 and n >= 0.8 * min(m["notes"], m["comparator_notes"]))


def build_leads(results):
    leads = []
    for r in results:
        if not context.anonymous_creator(rism.source(r["id"])):
            continue
        moves = [m for m in r["movements"] if "error" not in m]
        total = {m["inc"]: m["total"] for m in moves}
        by = collections.defaultdict(lambda: {"movs": set(), "srcs": set()})
        for c in r["candidates"]:
            if c["composer"] in ("Anonymus", ""):
                continue
            by[c["composer"]]["movs"] |= set(c["movements"])
            by[c["composer"]]["srcs"].add(c["id"])
        for comp, v in by.items():
            if len(v["movs"]) == 1:
                if any(v["movs"] & w["movs"] for c, w in by.items() if c != comp):
                    continue
                if len(v["srcs"]) < 2 and min(total.get(x, 99) for x in v["movs"]) > 2:
                    continue
            leads.append({"anon": r["id"], "label": r["label"], "composer": comp,
                          "matched": sorted(v["movs"]), "sources": sorted(v["srcs"])})
    return leads


NOT_PERSONS = ("Anonymus", "", "Compilations")
RIVAL_MARGIN = 6  # a rival diverges only if it stops at least this many pitches short of the winner


def _number(label):
    m = re.match(r"\d+(\.\d+)+", label or "")
    return m.group(0).rsplit(".", 1)[0] if m else label


def candidate_incipits(cid):
    """A candidate copy's incipits; tools/local_search.py points this at RISM's export while it
    applies the lead rule, so it need not fetch thousands of records from the API."""
    return rism.incipits(rism.source(cid))


def _alignments(p, q):
    """Every anchored alignment of two pitch sequences (one starting at its own first pitch, the other
    anywhere): [(pitches agreeing, reaches the end of either sequence)]. Unlike anchored(), keeps
    equally long alternatives and short ones, so a rival's agreement to an end is never hidden."""
    a, b = dedup(p), dedup(q)
    ia, ib = intervals(a), intervals(b)
    out = []
    for i, j in [(0, j) for j in range(len(ib) + 1)] + [(i, 0) for i in range(1, len(ia) + 1)]:
        n = 0
        while i + n < len(ia) and j + n < len(ib) and ia[i + n] == ib[j + n]:
            n += 1
        if n:
            out.append((n + 1, i + n + 1 >= len(a) or j + n + 1 >= len(b)))
    return out


def _composer_evidence(ainc, srcs):
    """Per anonymous incipit, the composer's evidence: whether an incipit counts (compare/matches),
    the counted overlap, the longest agreement of five or more pitches in any alignment of any of the
    composer's incipits, and whether any such alignment runs to the end of either incipit."""
    cands = [(cid, candidate_incipits(cid)) for cid in sorted(srcs)]
    out = []
    for inc in ainc:
        m = compare(inc, cands)
        longest, to_end = 0, False
        for p in (pitches(inc["data"], inc["keysig"]), pitches(inc["data"], inc["keysig"], graces=True)):
            for _, cincs in cands:
                for ci in cincs:
                    for q in (pitches(ci["data"], ci["keysig"]), pitches(ci["data"], ci["keysig"], graces=True)):
                        for n, end in _alignments(p, q):
                            if n >= 5:
                                longest = max(longest, n)
                                to_end = to_end or end
        out.append({"inc": inc["inc"], "counts": bool(m["source"]) and matches(m), "overlap": m["overlap"],
                    "longest": longest, "to_end": to_end})
    return out


def rival_triage(r, existing):
    """Full-comparison verdict on one source the quick rule left without a lead (see the module doc):
    None, or {tier, winner, rivals: [{composer, status, counts}]}."""
    if r["id"] in existing or not context.anonymous_creator(rism.source(r["id"])):
        return None
    by = collections.defaultdict(lambda: {"movs": set(), "srcs": set()})
    for c in r["candidates"]:
        if c["composer"] not in NOT_PERSONS:
            by[c["composer"]]["movs"] |= set(c["movements"])
            by[c["composer"]]["srcs"].add(c["id"])
    if not by:
        return None
    ainc = rism.incipits(rism.source(r["id"]))
    ev = {}
    for comp, v in by.items():
        per = _composer_evidence(ainc, v["srcs"])
        counted = [p for p in per if p["counts"]]
        ev[comp] = {"per": per, "numbers": {_number(p["inc"]) for p in counted},
                    "best": max([p["overlap"] for p in counted] + [0]), "copies": len(v["srcs"])}
    order = sorted(ev, key=lambda c: (-len(ev[c]["numbers"]), -ev[c]["best"], -ev[c]["copies"], c))
    winner = order[0]
    w = ev[winner]
    if not w["numbers"]:
        return {"tier": "none", "winner": winner, "rivals": []}
    # The runner-up must be beaten on the music, not on how many copies RISM holds.
    level = lambda c: (len(ev[c]["numbers"]), ev[c]["best"])
    runner_level = level(order[1]) if len(order) > 1 else (0, 0)
    won = [(k, p) for k, p in enumerate(w["per"]) if p["counts"]]
    rivals, tie = [], False
    for comp in order[1:]:
        x = ev[comp]
        status = "lacks"
        for k, p in won:
            q = x["per"][k]
            if q["longest"] < 5:
                continue  # nothing comparable: the copy may not encode this part; not evidence either way
            if q["to_end"] or q["longest"] > p["overlap"] - RIVAL_MARGIN:
                status = "agrees" if status != "diverges" else status
            else:
                status = "diverges"
        rivals.append({"composer": comp, "status": status, "counts": bool(x["numbers"])})
        tie = tie or status != "diverges"
    tie = tie or level(winner) == runner_level
    tier = "tie" if tie else ("A" if len(w["numbers"]) >= 2 else "B")
    return {"tier": tier, "winner": winner, "rivals": rivals, "movs": {c: sorted(by[c]["movs"]) for c in by},
            "srcs": {c: sorted(by[c]["srcs"]) for c in by}}


def full_comparison_leads(results, existing):
    leads, triage = [], {}
    for r in results:
        t = rival_triage(r, existing)
        if not t:
            continue
        triage[r["id"]] = {k: t[k] for k in ("tier", "winner", "rivals")}
        if t["tier"] not in ("A", "B"):
            continue
        keep = [t["winner"]] + [x["composer"] for x in t["rivals"] if x["counts"]]
        for comp in keep:
            leads.append({"anon": r["id"], "label": r["label"], "composer": comp, "matched": t["movs"][comp],
                          "sources": t["srcs"][comp], "rule": "full comparison", "tier": t["tier"],
                          "rivals": [x for x in t["rivals"] if x["composer"] != comp] if comp == t["winner"] else [],
                          "rival_of": "" if comp == t["winner"] else t["winner"]})
    return leads, triage


def larue_leads(slug, existing, results=()):
    """Leads from LaRue's Thematic Identifier (runs/<slug>/larue.json, written by tools/larue.py search):
    for a source with no other lead, each named LaRue composer whose RISM copies' openings agree with
    LaRue's letters becomes a lead on those copies, compared like any other. LaRue alone is a name,
    not a match: a hit with no RISM copy makes no lead."""
    path = f"runs/{slug}/larue.json"
    if not os.path.exists(path):
        return []
    with open(path) as f:
        rows = json.load(f)
    import larue  # noqa: E402  (surname comparison only; leads.py never reads LaRue's text)
    searched = {r["id"]: {c["composer"] for c in r["candidates"]} for r in results}
    out = []
    for row in rows:
        if row["anon"] in existing:
            continue
        by_composer = collections.defaultdict(lambda: {"sources": set(), "larue": []})
        for h in row["hits"]:
            for c in h.get("rism_copies", []):
                comp = rism.creator(rism.source(c["id"]))
                by_composer[comp]["sources"].add(c["id"])
                cite = {k: h.get(k) for k in ("line", "section", "page", "composer_code", "name", "letters_agreeing", "incipit")}
                if cite not in by_composer[comp]["larue"]:
                    by_composer[comp]["larue"].append(cite)
        for comp, v in sorted(by_composer.items()):
            # LaRue gives no rhythm, so it cannot break a tie: a composer whose copies the search already
            # returned for this source was weighed by the full comparison, and LaRue adds nothing.
            if any(larue.same_composer(comp, c) for c in searched.get(row["anon"], ())):
                continue
            out.append({"anon": row["anon"], "label": row["label"], "composer": comp,
                        "matched": sorted({c["incipit"] for c in v["larue"]}), "sources": sorted(v["sources"]),
                        "rule": "LaRue", "larue": v["larue"]})
    return out


def local_leads(slug, existing, results):
    """Leads from the local search of RISM's export (runs/<slug>/local.json, written by
    tools/local_search.py), for sources with no lead from the other conditions. The search has already
    merged its candidates with RISM's own results and applied conditions 1 and 2 to the union, and
    kept a lead only when that names one composer (by RISM's dated heading) with a local copy agreeing
    for 12 notes or more; local.json lists the leads that came out, and this only fetches those
    copies' headings. Marked "rule": "local search"."""
    path = f"runs/{slug}/local.json"
    if not os.path.exists(path):
        return []
    with open(path) as f:
        rows = {row["anon"]: row for row in json.load(f)["sources"]}
    labels = {r["id"]: r["label"] for r in results}
    out = []
    for anon, row in sorted(rows.items()):
        if anon in existing or anon not in labels:
            continue
        for lead in row.get("leads", []):
            out.append({"anon": anon, "label": labels[anon], "composer": rism.creator(rism.source(lead["sources"][0])),
                        "matched": lead["matched"], "sources": lead["sources"], "rule": "local search"})
    return out


def _pair(p, q):
    n, i, j = anchored(p, q)
    return n, i, j, sim(p, q)


def compare(inc, cands):
    """Every attributed incipit agreeing with one anonymous incipit, best first.

    Each pair is compared with grace notes dropped and kept, on both sides, and the better
    reading counts. Among equally long agreements a same-key, same-instrument witness ranks
    first, so the explanation does not rest on whichever copy happened to score a pitch higher.
    Incipits are identified by RISM's own labels ("1.2.1 Largo") and instrument, never by a
    computed movement number: RISM's numbering mixes movements, sections, parts and separate
    pieces, and only a reader of the record can tell which.
    """
    readings = [pitches(inc["data"], inc["keysig"]), pitches(inc["data"], inc["keysig"], graces=True)]
    witnesses = []
    for cid, cincs in cands:
        for k, ci in enumerate(cincs):
            best = None
            for p in readings:
                for q in (pitches(ci["data"], ci["keysig"]), pitches(ci["data"], ci["keysig"], graces=True)):
                    n, i, j, agree = _pair(p, q)
                    cand = (n, agree, i, j, p, q)
                    if best is None or cand[:2] > best[:2]:
                        best = cand
            n, agree, i, j, p, q = best
            if n < 5:
                continue
            witnesses.append({"source": cid, "source_inc": ci["inc"], "source_voice": ci["voice"],
                              "source_first": k == 0, "source_keysig": ci["keysig"], "source_text": ci["text"],
                              "overlap": n, "agree": agree, "offset": [i, j],
                              "figuration": round(figuration(p, i, n), 2), "notes": len(dedup(p)),
                              "comparator_notes": len(dedup(q)),
                              "same_key": ci["keysig"] == inc["keysig"], "same_voice": bool(ci["voice"]) and ci["voice"] == inc["voice"]})
    for w in witnesses:
        w["eligible"] = matches(w)
    # The reported match is the best witness that counts (matches()); a longer agreement that fails
    # the figuration test must not hide a shorter one that passes. Failing candidates stay listed.
    witnesses.sort(key=lambda w: (-w["eligible"], -w["overlap"], -w["same_key"], -w["same_voice"], -w["agree"], w["source"], w["source_inc"]))
    base = {"inc": inc["inc"], "voice": inc["voice"], "keysig": inc["keysig"], "text": inc["text"],
            "notes": len(dedup(readings[0])), "agree": 0, "overlap": 0, "source": None}
    if witnesses:
        base.update({k: v for k, v in witnesses[0].items()})
        keep = ("source", "source_inc", "source_voice", "overlap", "agree", "offset", "figuration", "same_key", "same_voice", "eligible")
        base["witnesses"] = [{k: w[k] for k in keep} for w in witnesses[1:] if w["eligible"]][:8]
        base["failed_witnesses"] = [{k: w[k] for k in keep} for w in witnesses[1:] if not w["eligible"] and w["overlap"] >= 8][:4]
    return base


def evidence(lead):
    a = rism.source(lead["anon"])
    cand_srcs = [(cid, rism.source(cid)) for cid in lead["sources"][:12]]
    cands = [(cid, rism.incipits(s)) for cid, s in cand_srcs]
    ainc = rism.incipits(a)
    incs = [compare(inc, cands) for inc in ainc]
    counted = [m for m in incs if m["source"] and matches(m)]
    for m in incs:
        if m["source"]:
            m["text_agreement"] = context.text_agreement(m["text"], m["source_text"])
    yrs = rism.years(a)
    return {**lead, "incipits": incs,
            "incipits_matched": [m["inc"] for m in counted],
            "distinct_numbers_matched": sorted({re.match(r"[\d.]+", m["inc"]).group(0).rsplit(".", 1)[0] for m in counted
                                                if re.match(r"\d+\.\d+", m["inc"])}),
            "internal_matches": sorted({f"{m['inc']} -> {m['source']} {m['source_inc']}" for m in counted
                                        if m["inc"].split(" ")[0] != m["source_inc"].split(" ")[0]}),
            "vocal_matches": sorted({f"{m['source']} {m['source_inc']}" for m in counted if context.vocal_label(m["source_inc"])}),
            "text_mismatch": sorted({f"{m['inc']} / {m['source']} {m['source_inc']}" for m in counted if m.get("text_agreement") == "different"}),
            "transposed": any(context.keysig_fifths(m["keysig"]) != context.keysig_fifths(m["source_keysig"]) for m in counted),
            "key_label_mismatch": context.key_label_mismatch(lead["label"], ainc[0]["keysig"] if ainc else None),
            "life": [int(x) for x in re.findall(r"(\d{4})", lead["composer"])],
            "copy_years": [min(yrs), max(yrs)] if yrs else None,
            "names_composer": lead["composer"].split(",")[0].split(" (")[0] in json.dumps(a, ensure_ascii=False),
            "catalogue_number_in_title": bool(CATNO.search(lead["label"])),
            "title_names_work": sorted({m["source"] for m in counted
                                        if context.same_work_title(a, rism.source(m["source"]))}),
            "prior_documentation": [{"source": c, "text": t} for c, t in context.prior_documentation(lead["anon"], a, cand_srcs)],
            "attribution_flags": context.attribution_flags(lead["composer"], cand_srcs),
            "anonymous_record_authorship": context.authorship_notes(a, lead["composer"]),
            "competitors": specificity(a, lead)}


def specificity(a, lead):
    """Composers other than the lead's returned by a five-bar search of each matched incipit."""
    other = set()
    for inc in rism.incipits(a):
        if inc["inc"] not in lead["matched"]:
            continue
        frag = "/".join([m for m in inc["data"].split("/") if m.strip()][:5])
        try:
            r = rism.search_incipit(frag, inc["keysig"], inc["timesig"])
        except Exception:
            continue
        for item in r.get("items", []):
            src = item["id"].split("/incipits")[0]
            if rism.rid(src) == lead["anon"]:
                continue
            c = rism.creator(rism.get(src))
            if c not in ("Anonymus", "") and c.split(" (")[0] != lead["composer"].split(" (")[0]:
                other.add(c)
    return sorted(other)


def classify(e):
    if e["names_composer"] or e["catalogue_number_in_title"] or e["prior_documentation"]:
        return "known"
    if e["life"] and e["copy_years"] and e["copy_years"][1] < e["life"][0] + 12:
        return "date-impossible"
    if len(e["life"]) > 1 and e["life"][1] < 1690:
        return "date-early"  # possible (an older sinfonia, a later arrangement); review, do not reject
    n = len(e["incipits_matched"])
    if len(e["distinct_numbers_matched"]) >= 2:
        return "strong"
    if n and len(e["sources"]) >= 2:
        return "good"
    if n:
        return "plausible"
    return "weak"


def main(slug, triage_out=None):
    with open(f"runs/{slug}/results.json") as f:
        results = json.load(f)
    leads = build_leads(results)
    extra, triage = full_comparison_leads(results, {e["anon"] for e in leads})
    print("full comparison:", dict(collections.Counter(t["tier"] for t in triage.values())))
    if triage_out:
        with open(triage_out, "w") as f:
            json.dump(triage, f, ensure_ascii=False, indent=1)
        return
    leads += extra
    leads += larue_leads(slug, {e["anon"] for e in leads}, results)
    leads += local_leads(slug, {e["anon"] for e in leads}, results)
    with ThreadPoolExecutor(6) as ex:
        out = list(ex.map(evidence, leads))
    for e in out:
        e["class"] = classify(e)
    out.sort(key=lambda e: (e["anon"], e["composer"]))
    with open(f"runs/{slug}/leads.json", "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(len(out), "leads", dict(collections.Counter(e["class"] for e in out)))


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[2] == "--triage":
        main(sys.argv[1], sys.argv[3])
    else:
        main(sys.argv[1])
