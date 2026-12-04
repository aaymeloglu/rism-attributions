"""Blind re-read packets for confirmed identifications.

Every verdict was made with the attributed copy in view. A packet item gives a reviewer one
anonymous opening and four lettered candidates, with no composer, title or RISM number, and an
item ID that says nothing about its kind. Decoys are chosen to be hard:

  1. rivals: other RISM incipits that RISM's own incipit search returns for the anonymous
     opening (three and five bars, same key and metre), i.e. other music that starts the same
     way, other composers first;
  2. candidates that failed for this anonymous copy (rejected leads);
  3. openings from the pool of compared incipits with the highest pitch agreement.

Where the matched incipit's metre differs from the anonymous one, at least one decoy shares the
matched incipit's metre, so metre does not single it out.

Item kinds (in key.json only):
  test      a counted match of a confirmed lead not noted in RISM; expected: the matched copy
  movement  an encoded incipit of such a lead that did not count, against the best-agreeing incipit
            of the composer's copies; expected: unknown (the review decides)
  control   a copy whose leads were all rejected, against its failed candidate; expected: none

  movement-search  (separate packet) an uncounted incipit against the four most similar incipits of
            the composer's copies, ranked with and without key signatures, the same-numbered incipit of
            the matched copy always included; no decoys, expected: unknown

  python tools/blind.py build <outdir> [--batches N] [--new --controls N --review blind-YYYY-MM-DD --seed N]
        --new builds items only for confirmed leads with no row in data/reviewed_incipits.csv yet
  python tools/blind.py movements <outdir> [--batches N]
  python tools/blind.py reread <srcdir> <outdir> <items.json>   re-issue items (same candidates, re-rendered
                                                                 notes, new IDs), e.g. after a decoder fix
  python tools/blind.py score <outdir>
  python tools/blind.py csv <scored dir> [<scored dir> ...]   rebuild data/reviewed_incipits.csv

The CSV holds one row per anonymous incipit. A pair counts ("same") only when every blind
judgment of that exact pair was "same"; a counted pair, or one some reading called the same,
that was judged "unsure" or "different" anywhere is recorded as such and does not count. A re-issued item (reread) replaces the item it re-issues.
Rows reviewed by hand (review starting "hand") are kept as they are.
"""
import functools
import json
import os
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import notation  # noqa: E402
import pae  # noqa: E402
import genres  # noqa: E402
import rism  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GENRES = genres.searched_slugs()


@functools.lru_cache(maxsize=None)
def _incipits(source_id):
    return tuple(rism.incipits(rism.source(source_id)))


@functools.lru_cache(maxsize=None)
def _creator(source_id):
    return rism.creator(rism.source(source_id))


@functools.lru_cache(maxsize=None)
def _pitches(data, keysig):
    return tuple(pae.pitches(data, keysig))


def incipit(source_id, label):
    """The incipit with this label (or, failing that, this number, e.g. '1.1.1') in a source."""
    incs = _incipits(source_id)
    num = label.split(" ")[0]
    for i in [i for i in incs if i["inc"] == label] + [i for i in incs if i["inc"].split(" ")[0] == num]:
        return {**i, "_src": source_id}
    return None


def show(i):
    out = {"clef": i["clef"], "key_signature": i["keysig"] or "none", "time_signature": i["timesig"],
           "voice": i.get("voice", ""), "pae": i["data"],
           "notes": notation.readable(i["clef"], i["keysig"], i["timesig"], i["data"])}
    if i.get("text"):
        out["text"] = i["text"]
    return out


def agree(a, b):
    return pae.anchored(list(_pitches(a["data"], a["keysig"])), list(_pitches(b["data"], b["keysig"])))[0]


def rivals(anon_id, a, exclude):
    """Incipits RISM's incipit search returns for the first three and five bars of `a`."""
    bars = [m for m in a["data"].split("/") if m.strip()]
    seen, out = set(), []
    for n in (3, 5):
        if len(bars) < n and n == 5:
            continue
        try:
            r = rism.search_incipit("/".join(bars[:n]), a["keysig"], a["timesig"])
        except Exception:  # noqa: BLE001  (a failed search leaves the other decoy sources)
            continue
        for item in r.get("items", []):
            src, _, num = item["id"].partition("/incipits/")
            sid = rism.rid(src)
            if sid == anon_id or sid in exclude or (sid, num) in seen:
                continue
            seen.add((sid, num))
            i = incipit(sid, num)
            if i:
                i["_creator"] = _creator(sid)
                out.append(i)
    return out


class Builder:
    def __init__(self, seed, only=None, controls=30, review="blind-2026-11-30"):
        self.rnd = random.Random(seed)
        self.only, self.controls, self.review = only, controls, review
        self.rows = json.load(open(ROOT / "data" / "attributions.json"))
        self.leads = {}
        self.by_anon = defaultdict(list)
        self.pool = []
        seen = set()
        for g in GENRES:
            for e in json.load(open(ROOT / "runs" / g / "leads.json")):
                self.leads[(e["anon"], e["composer"])] = e
                self.by_anon[e["anon"]].append(e)
                for m in e["incipits"]:
                    if m.get("source") and m.get("source_inc") and (m["source"], m["source_inc"]) not in seen:
                        seen.add((m["source"], m["source_inc"]))
                        self.pool.append((m["source"], m["source_inc"]))
        self.verdict = {(r["id"], l["composer"]): l["verdict"] for r in self.rows for l in r["leads"]}
        self.items, self.key = [], {}

    def decoys(self, anon_id, a, true, exclude, composer):
        """Up to three hard decoys; see the module docstring."""
        cands = []
        for i in rivals(anon_id, a, exclude):
            other = i["_creator"] not in ("Anonymus", "") and i["_creator"].split(" (")[0] != composer.split(" (")[0]
            cands.append((0 if other else 1, -agree(a, i), "rival", i))
        for e in self.by_anon[anon_id]:
            if self.verdict.get((anon_id, e["composer"])) != "rejected":
                continue
            for m in e["incipits"]:
                if m.get("source_inc") and m["source"] not in exclude:
                    i = incipit(m["source"], m["source_inc"])
                    if i:
                        cands.append((2, -agree(a, i), "rejected", i))
        cands.sort(key=lambda c: (c[0], c[1]))
        out, used = [], set(exclude)
        for _, _, kind, i in cands:
            if len(out) == 3:
                break
            if i["_src"] not in used:
                out.append((kind, i))
                used.add(i["_src"])
        if len(out) < 3:
            scored = []
            for src, lab in self.pool:
                if src in used:
                    continue
                i = incipit(src, lab)
                if i and i["timesig"] in {a["timesig"], (true or a)["timesig"]}:
                    scored.append((-agree(a, i), src, i))
            scored.sort(key=lambda x: (x[0], x[1]))
            for _, src, i in scored:
                if len(out) == 3:
                    break
                if src not in used:
                    out.append(("pool", i))
                    used.add(src)
        # The matched incipit must not be the only one in its metre when that differs from the anonymous one.
        if true and true["timesig"] != a["timesig"] and not any(i["timesig"] == true["timesig"] for _, i in out):
            for src, lab in self.pool:
                if src in used:
                    continue
                i = incipit(src, lab)
                if i and i["timesig"] == true["timesig"]:
                    out[-1] = ("pool-metre", i)
                    break
        return out

    def add(self, kind, anon_id, a, true, exclude, composer, meta):
        ds = self.decoys(anon_id, a, true, exclude, composer)
        cands = ([("true", true)] if true else []) + ds
        order = list(range(len(cands)))
        self.rnd.shuffle(order)
        letters = "ABCD"
        iid = "".join(self.rnd.choice("BCDFGHJKLMNPQRSTVWXZ") for _ in range(5))
        while iid in self.key:
            iid = "".join(self.rnd.choice("BCDFGHJKLMNPQRSTVWXZ") for _ in range(5))
        self.items.append({"item": iid, "anonymous": show(a),
                           "candidates": {letters[k]: show(cands[j][1]) for k, j in enumerate(order)}})
        expected = letters[order.index(0)] if true else None
        if len(self.key) % 25 == 0:
            print(len(self.key), "items", flush=True)
        self.key[iid] = {"kind": kind, "anon_id": anon_id, "composer": composer, "expected": expected, "review": self.review, **meta,
                         "candidates": {letters[k]: {"role": cands[j][0], "source": cands[j][1]["_src"],
                                                     "incipit": cands[j][1]["inc"], "agree": agree(a, cands[j][1])}
                                        for k, j in enumerate(order)}}

    def run(self):
        for r in self.rows:
            for l in r["leads"]:
                if l["verdict"] != "confirmed" or l["prior"] != "new":
                    continue
                if self.only is not None and (r["id"], l["composer"]) not in self.only:
                    continue
                e = self.leads[(r["id"], l["composer"])]
                exclude = {r["id"]} | set(e["sources"])
                for p in l["incipits"]:
                    exclude |= {w["source"] for w in p.get("witnesses", [])}
                for p in l["incipits"]:
                    a = incipit(r["id"], p["incipit"])
                    if not a:
                        continue
                    if p.get("counts") and p.get("match"):
                        true = incipit(p["match"]["source"], p["match"]["incipit"])
                        self.add("test", r["id"], a, true, exclude, l["composer"],
                                 {"anon_incipit": p["incipit"], "match_source": p["match"]["source"],
                                  "match_incipit": p["match"]["incipit"]})
                    else:
                        best = None
                        for cid in e["sources"]:
                            for ci in _incipits(cid):
                                n = agree(a, ci)
                                if best is None or n > best[0]:
                                    best = (n, cid, ci)
                        if best and best[0] >= 3:
                            true = {**best[2], "_src": best[1]}
                            self.add("movement", r["id"], a, true, exclude, l["composer"],
                                     {"anon_incipit": p["incipit"], "match_source": best[1], "match_incipit": best[2]["inc"]})
        rejected_only = [r for r in self.rows if r["leads"] and all(l["verdict"] == "rejected" for l in r["leads"])]
        self.rnd.shuffle(rejected_only)
        n = 0
        for r in rejected_only:
            if n == self.controls:
                break
            cand = [(m["source"], m["source_inc"], m["inc"]) for e in self.by_anon[r["id"]] for m in e["incipits"] if m.get("source_inc")]
            if not cand:
                continue
            src, lab, anon_lab = cand[0]
            a, near = incipit(r["id"], anon_lab), incipit(src, lab)
            if not a or not near:
                continue
            ds = self.decoys(r["id"], a, None, {r["id"], src}, r["leads"][0]["composer"])
            cands = [("near-miss", near)] + ds
            self.rnd.shuffle(cands)
            iid = "".join(self.rnd.choice("BCDFGHJKLMNPQRSTVWXZ") for _ in range(5))
            self.items.append({"item": iid, "anonymous": show(a),
                               "candidates": {"ABCD"[k]: show(c[1]) for k, c in enumerate(cands)}})
            self.key[iid] = {"kind": "control", "anon_id": r["id"], "composer": "", "expected": None, "review": self.review, "anon_incipit": anon_lab,
                             "candidates": {"ABCD"[k]: {"role": c[0], "source": c[1]["_src"], "incipit": c[1]["inc"],
                                                        "agree": agree(a, c[1])} for k, c in enumerate(cands)}}
            n += 1
        self.rnd.shuffle(self.items)


def loose_agree(a, b):
    """Agreement with key signatures applied, or ignored (a copy may be encoded without one)."""
    plain = pae.anchored(list(_pitches(a["data"], "")), list(_pitches(b["data"], "")))[0]
    return max(agree(a, b), plain)


def movements(outdir, batches=3, seed=20261201):
    rnd = random.Random(seed)
    b = Builder(seed)
    items, key = [], {}
    for r in b.rows:
        for l in r["leads"]:
            if l["verdict"] != "confirmed" or l["prior"] != "new":
                continue
            e = b.leads[(r["id"], l["composer"])]
            matched = next((p["match"]["source"] for p in l["incipits"] if p.get("counts") and p.get("match")), None)
            for p in l["incipits"]:
                if p.get("counts"):
                    continue
                a = incipit(r["id"], p["incipit"])
                if not a:
                    continue
                scored = sorted(((loose_agree(a, ci), cid, ci) for cid in e["sources"] for ci in _incipits(cid)),
                                key=lambda x: (-x[0], x[1], x[2]["inc"]))
                picks, seen = [], set()
                same_no = [(0, matched, ci) for ci in (_incipits(matched) if matched else ())
                           if ci["inc"].split(" ")[0] == p["incipit"].split(" ")[0]]
                for n, cid, ci in same_no[:1] + scored:
                    if (cid, ci["inc"]) in seen or len(picks) == 4:
                        continue
                    seen.add((cid, ci["inc"]))
                    picks.append({**ci, "_src": cid})
                if not picks:
                    continue
                rnd.shuffle(picks)
                iid = "".join(rnd.choice("BCDFGHJKLMNPQRSTVWXZ") for _ in range(5))
                items.append({"item": iid, "anonymous": show(a), "candidates": {"ABCD"[k]: show(c) for k, c in enumerate(picks)}})
                key[iid] = {"kind": "movement-search", "anon_id": r["id"], "composer": l["composer"], "expected": None,
                            "anon_incipit": p["incipit"],
                            "candidates": {"ABCD"[k]: {"role": "composer-copy", "source": c["_src"], "incipit": c["inc"],
                                                       "agree": loose_agree(a, c)} for k, c in enumerate(picks)}}
    rnd.shuffle(items)
    os.makedirs(outdir, exist_ok=True)
    size = -(-len(items) // batches)
    for k in range(batches):
        chunk = items[k * size:(k + 1) * size]
        if chunk:
            json.dump(chunk, open(os.path.join(outdir, f"batch_{k + 1:02d}.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(key, open(os.path.join(outdir, "key.json"), "w"), ensure_ascii=False, indent=1)
    print(len(items), "movement-search items")


def build(outdir, batches=12, seed=20261130, only=None, controls=30, review="blind-2026-11-30"):
    b = Builder(seed, only, controls, review)
    b.run()
    os.makedirs(outdir, exist_ok=True)
    size = -(-len(b.items) // batches)
    for k in range(batches):
        chunk = b.items[k * size:(k + 1) * size]
        if chunk:
            json.dump(chunk, open(os.path.join(outdir, f"batch_{k + 1:02d}.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(b.key, open(os.path.join(outdir, "key.json"), "w"), ensure_ascii=False, indent=1)
    kinds = Counter(v["kind"] for v in b.key.values())
    hard = sum(1 for v in b.key.values() if v["kind"] == "test" and v["expected"]
               and max(c["agree"] for l, c in v["candidates"].items() if l != v["expected"]) >= v["candidates"][v["expected"]]["agree"])
    rival = sum(1 for v in b.key.values() if v["kind"] == "test" and any(c["role"] == "rival" for c in v["candidates"].values()))
    print(len(b.items), "items", dict(kinds), "| tests with a RISM-search rival:", rival,
          "| tests where a decoy agrees on as many pitches as the match:", hard)


def _round(d):
    """A round's directory as recorded in a reissue's key: relative to the repository."""
    return os.path.relpath(os.path.abspath(d), ROOT)


def reread(srcdir, outdir, ids, batches=2, seed=20261202):
    rnd = random.Random(seed)
    key = json.load(open(os.path.join(srcdir, "key.json")))
    items = [it for p in sorted(Path(srcdir).glob("batch_*.json")) for it in json.load(open(p)) if it["item"] in ids]
    seen, out, newkey = set(), [], {}
    for it in items:
        if it["item"] in seen:
            continue
        seen.add(it["item"])
        def again(v):
            ks = "" if v["key_signature"] == "none" else v["key_signature"]
            w = dict(v)
            w["notes"] = notation.readable(v["clef"], ks, v["time_signature"], v["pae"])
            return w
        iid = "".join(rnd.choice("BCDFGHJKLMNPQRSTVWXZ") for _ in range(5))
        out.append({"item": iid, "anonymous": again(it["anonymous"]),
                    "candidates": {c: again(v) for c, v in it["candidates"].items()}})
        newkey[iid] = {**key[it["item"]], "reissue_of": it["item"], "reissue_round": _round(srcdir)}
    rnd.shuffle(out)
    os.makedirs(outdir, exist_ok=True)
    size = -(-len(out) // batches)
    for k in range(batches):
        chunk = out[k * size:(k + 1) * size]
        if chunk:
            json.dump(chunk, open(os.path.join(outdir, f"batch_{k + 1:02d}.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(newkey, open(os.path.join(outdir, "key.json"), "w"), ensure_ascii=False, indent=1)
    print(len(out), "items re-issued")


def score(outdir):
    key = json.load(open(os.path.join(outdir, "key.json")))
    answers = {}
    packets = {it["item"]: it for p in sorted(Path(outdir).glob("batch_*.json")) for it in json.load(open(p))}
    for p in sorted(Path(outdir).glob("answers_*.json")):
        for a in json.load(open(p)):
            answers[a["item"]] = a
    report = []
    for iid, k in sorted(key.items()):
        a = answers.get(iid)
        if not a:
            report.append({"item": iid, **k, "outcome": "missing"})
            continue
        v = {c: x["verdict"] for c, x in a["candidates"].items()}
        unanswered = sorted(set(packets.get(iid, {}).get("candidates", {})) - set(v))
        same = sorted(c for c, x in v.items() if x == "same")
        unsure = sorted(c for c, x in v.items() if x == "unsure")
        exp = k["expected"]
        if k["kind"] == "control":
            outcome = "same-found" if same else "unsure" if unsure else "none"
        elif k["kind"] == "movement-search":
            outcome = "same-found" if same else "unsure" if unsure else "none"
        elif exp in same:
            outcome = "same" if same == [exp] else "same+decoy"
        elif exp in unsure:
            outcome = "unsure"
        else:
            outcome = "different"
        report.append({"item": iid, **k, "outcome": outcome, "same": same, "unsure": unsure, "unanswered": unanswered,
                       "reasons": {c: x.get("reason", "") for c, x in a["candidates"].items()},
                       "notes_agreeing": {c: x.get("notes_agreeing") for c, x in a["candidates"].items() if x["verdict"] == "same"}})
    json.dump(report, open(os.path.join(outdir, "scored.json"), "w"), ensure_ascii=False, indent=1)
    print(dict(Counter((x["kind"], x["outcome"]) for x in report)))


def to_csv(dirs, path=ROOT / "data" / "reviewed_incipits.csv"):
    import csv
    reports = [{**x, "_round": _round(d)} for d in dirs for x in json.load(open(os.path.join(d, "scored.json")))]
    # Item IDs recur across rounds built with the same seed, so a reissue supersedes only the reading it
    # repeats. reread() records the round and item it re-issues; older reissues, which carry only the item,
    # supersede the item with that ID, the same anonymous incipit and the same candidates.
    def _pair(x):
        cands = tuple(sorted((c, v["source"], v["incipit"]) for c, v in x["candidates"].items()))
        return (x["anon_id"], x["composer"], x["anon_incipit"], cands)
    by_round = {(x["reissue_round"], x["reissue_of"]) for x in reports if x.get("reissue_round")}
    by_pair = {(x["reissue_of"],) + _pair(x) for x in reports if x.get("reissue_of") and not x.get("reissue_round")}
    pairs = defaultdict(list)  # (anon, composer, anon incipit) -> [(source, incipit, verdict, review)]
    for x in reports:
        if (x["_round"], x["item"]) in by_round or (x["item"],) + _pair(x) in by_pair \
                or x["kind"] == "control" or x["outcome"] == "missing":
            continue
        verdicts = {c: ("same" if c in x["same"] else "unsure" if c in x["unsure"] else "different") for c in x["candidates"]}
        for c in x.get("unanswered", []):
            verdicts.pop(c, None)
        for c, v in verdicts.items():
            cand = x["candidates"][c]
            if x["kind"] in ("test", "movement") and c != x["expected"]:
                continue  # decoys: a "same" here is information about the decoy, not this pair
            if x["kind"] == "movement-search" and v == "different":
                continue  # one of several candidates; not a judgment on the anonymous incipit's match
            pairs[(x["anon_id"], x["composer"], x["anon_incipit"])].append((cand["source"], cand["incipit"], v, x["kind"], x.get("review", "blind-2026-11-30")))
    with open(path) as f:
        hand = [r for r in csv.DictReader(f) if r["review"].startswith("hand")]
    handkeys = {(r["anon_id"], r["composer"], r["incipit"]) for r in hand}
    # Copies the lead's counted incipits matched: preferred when two copies are both judged the same.
    main = defaultdict(set)
    for (a, comp, inc), js in pairs.items():
        for src, sinc, v, kind, _ in js:
            if kind == "test" and v == "same":
                main[(a, comp)].add(src)
    rows = []
    for (a, comp, inc), js in sorted(pairs.items()):
        if (a, comp, inc) in handkeys:
            continue
        by_pair = defaultdict(list)
        tested = {(src, sinc) for src, sinc, v, kind, _ in js if kind == "test"}
        review = min(lab for *_, lab in js)
        for src, sinc, v, kind, _ in js:
            by_pair[(src, sinc)].append(v)
        clean = [(p, vs) for p, vs in by_pair.items() if all(v == "same" for v in vs)]
        if clean:
            (src, sinc), vs = max(clean, key=lambda pv: (len(pv[1]), pv[0][0] in main[(a, comp)]))
            rows.append({"anon_id": a, "composer": comp, "incipit": inc, "source": src, "source_incipit": sinc,
                         "outcome": "same", "review": review,
                         "note": "" if len(vs) == 1 else f"same in {len(vs)} blind readings"})
        else:
            (src, sinc), vs = max(by_pair.items(), key=lambda pv: pv[1].count("same"))
            # Record a failure only for a pair the method had counted (a test) or one some reading
            # called the same; a candidate that was merely the closest other incipit is not shown.
            if (src, sinc) not in tested and "same" not in vs:
                continue
            worst = "different" if "different" in vs else "unsure"
            rows.append({"anon_id": a, "composer": comp, "incipit": inc, "source": src, "source_incipit": sinc,
                         "outcome": worst, "review": review,
                         "note": "judgments: " + ", ".join(vs) if len(set(vs)) > 1 else ""})
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["anon_id", "composer", "incipit", "source", "source_incipit", "outcome", "review", "note"])
        w.writeheader()
        w.writerows(hand + rows)
    print(len(hand), "hand rows,", Counter(r["outcome"] for r in rows), "blind rows")


if __name__ == "__main__":
    if sys.argv[1] == "build":
        opt = lambda name, default: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default
        only = None
        if "--new" in sys.argv:  # only confirmed leads with no reviewed incipit yet (a new genre or pass)
            import csv
            with open(ROOT / "data" / "reviewed_incipits.csv") as f:
                done = {(r["anon_id"], r["composer"]) for r in csv.DictReader(f)}
            only = {(r["id"], l["composer"]) for r in json.load(open(ROOT / "data" / "attributions.json"))
                    for l in r["leads"] if (r["id"], l["composer"]) not in done}
        build(sys.argv[2], int(opt("--batches", 12)), int(opt("--seed", 20261130)), only, int(opt("--controls", 30)),
              opt("--review", "blind-2026-11-30"))
    elif sys.argv[1] == "reread":
        reread(sys.argv[2], sys.argv[3], set(json.load(open(sys.argv[4]))))
    elif sys.argv[1] == "movements":
        movements(sys.argv[2], int(sys.argv[sys.argv.index("--batches") + 1]) if "--batches" in sys.argv else 3)
    elif sys.argv[1] == "csv":
        to_csv(sys.argv[2:])
    else:
        score(sys.argv[2])
