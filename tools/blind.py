"""Blind re-read packets for confirmed identifications.

Every verdict so far was made with the attributed copy in view. Each packet item gives a
reviewer one anonymous opening and four lettered candidates with no composer, title or RISM
number. For a test item one candidate is the copy the verdict matched and the others are
decoys: a candidate that failed for this anonymous copy where one exists, plus openings in
the same metre that do not agree. A control item comes from a copy whose leads were all
rejected, so the expected answer there is that nothing matches.

  python tools/blind.py build <outdir> [--batches N]   write batch_NN.json + key.json
  python tools/blind.py movements <outdir> <pairs.json> blind items for movements the automatic
                                                       comparison did not count, against the same-numbered
                                                       incipit of the attributed copy (expected answer unknown)
  python tools/blind.py score <outdir>                 compare answers_NN.json to key.json
"""
import json
import os
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import notation  # noqa: E402
import pae  # noqa: E402
import rism  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GENRES = ["symphonies", "concertos", "operas", "overtures"]


def incipit(source_id, label):
    """The incipit with this label (or, failing that, this number, e.g. '1.1.1') in a source."""
    incs = rism.incipits(rism.source(source_id))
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
    return pae.anchored(pae.pitches(a["data"], a["keysig"]), pae.pitches(b["data"], b["keysig"]))[0]


def build(outdir, batches=10, seed=20261129, pairs=None):
    rnd = random.Random(seed)
    rows = json.load(open(ROOT / "data" / "attributions.json"))
    leads = {g: json.load(open(ROOT / "runs" / g / "leads.json")) for g in GENRES}
    by_anon = defaultdict(list)
    pool = {}  # (source, inc label) -> (genre, incipit)
    for g, L in leads.items():
        for e in L:
            by_anon[e["anon"]].append(e)
            for m in e["incipits"]:
                if m.get("source") and m.get("source_inc"):
                    pool.setdefault((m["source"], m["source_inc"]), g)
    verdicts = {(r["id"], l["composer"]): (r, l) for r in rows for l in r["leads"]}

    def decoys(anon_inc, exclude, genre, n, hard=()):
        out = []
        for src, lab in hard:
            if src in exclude or len(out) >= n:
                continue
            i = incipit(src, lab)
            if i and agree(anon_inc, i) < 8:
                out.append(i)
                exclude.add(src)
        keys = list(pool)
        rnd.shuffle(keys)
        keys.sort(key=lambda k: pool[k] != genre)  # same genre first, otherwise random
        for same_metre in (True, False):  # an unusual metre may have too few decoys of its own
            for src, lab in keys:
                if len(out) >= n:
                    break
                if src in exclude:
                    continue
                i = incipit(src, lab)
                if not i or (same_metre and i["timesig"] != anon_inc["timesig"]) or agree(anon_inc, i) >= 5:
                    continue
                out.append(i)
                exclude.add(src)
        return out

    items, key = [], {}
    if pairs is not None:
        for anon_id, composer, anon_lab, comp, comp_lab in pairs:
            anon_inc, cand = incipit(anon_id, anon_lab), incipit(comp, comp_lab)
            if not anon_inc or not cand:
                continue
            genre = next(r["genre"] for r in rows if r["id"] == anon_id)
            cands = [cand] + decoys(anon_inc, {anon_id, comp}, genre, 3)
            order = list(range(len(cands)))
            rnd.shuffle(order)
            iid = f"M{len(items) + 1:03d}"
            items.append({"item": iid, "anonymous": show(anon_inc),
                          "candidates": {"ABCD"[k]: show(cands[j]) for k, j in enumerate(order)}})
            key[iid] = {"kind": "movement", "anon_id": anon_id, "composer": composer, "genre": genre,
                        "anon_incipit": anon_lab, "true": "ABCD"[order.index(0)], "match_source": comp, "match_incipit": comp_lab}
        rows = []
    for r in rows:
        for l in r["leads"]:
            if (l["verdict"], l["attribution"], l["prior"]) != ("confirmed", "secure", "new"):
                continue
            witnesses = {w["source"] for i in l["incipits"] for w in i.get("witnesses", [])}
            for inc in l["incipits"]:
                if not inc.get("counts") or not inc.get("match"):
                    continue
                anon_inc = incipit(r["id"], inc["incipit"])
                true = incipit(inc["match"]["source"], inc["match"]["incipit"])
                if not anon_inc or not true:
                    continue
                hard = [(m["source"], m["source_inc"]) for e in by_anon[r["id"]] if verdicts.get((r["id"], e["composer"]), (0, {}))[1].get("verdict") == "rejected"
                        for m in e["incipits"] if m.get("source_inc") and m["inc"] == inc["incipit"].split(" ")[0]]
                exclude = {r["id"], inc["match"]["source"]} | witnesses
                cands = [true] + decoys(anon_inc, exclude, r["genre"], 3, hard)
                order = list(range(len(cands)))
                rnd.shuffle(order)
                iid = f"T{len(items) + 1:03d}"
                items.append({"item": iid, "anonymous": show(anon_inc),
                              "candidates": {"ABCD"[k]: show(cands[j]) for k, j in enumerate(order)}})
                key[iid] = {"kind": "test", "anon_id": r["id"], "composer": l["composer"], "genre": r["genre"],
                            "anon_incipit": inc["incipit"], "true": "ABCD"[order.index(0)],
                            "sources": {"ABCD"[k]: (cands[j].get("_src") or "") for k, j in enumerate(order)},
                            "match_source": inc["match"]["source"], "match_incipit": inc["match"]["incipit"]}
    # Controls: anonymous copies whose every lead was rejected.
    rejected_only = [] if pairs is not None else [r for r in rows if r["leads"] and all(l["verdict"] == "rejected" for l in r["leads"])]
    rnd.shuffle(rejected_only)
    for r in rejected_only[:30]:
        es = by_anon[r["id"]]
        cand = [(m["source"], m["source_inc"], m["inc"]) for e in es for m in e["incipits"] if m.get("source_inc")]
        if not cand:
            continue
        src, lab, anon_lab = cand[0]
        anon_inc, near = incipit(r["id"], anon_lab), incipit(src, lab)
        if not anon_inc or not near:
            continue
        cands = [near] + decoys(anon_inc, {r["id"], src}, r["genre"], 3)
        rnd.shuffle(cands)
        iid = f"T{len(items) + 1:03d}"
        items.append({"item": iid, "anonymous": show(anon_inc),
                      "candidates": {"ABCD"[k]: show(c) for k, c in enumerate(cands)}})
        key[iid] = {"kind": "control", "anon_id": r["id"], "genre": r["genre"], "anon_incipit": anon_lab,
                    "true": None, "near_miss_source": src, "near_miss_incipit": lab}
    rnd.shuffle(items)
    os.makedirs(outdir, exist_ok=True)
    size = -(-len(items) // batches)
    for b in range(batches):
        chunk = items[b * size:(b + 1) * size]
        if chunk:
            json.dump(chunk, open(os.path.join(outdir, f"batch_{b + 1:02d}.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(key, open(os.path.join(outdir, "key.json"), "w"), ensure_ascii=False, indent=1)
    kinds = defaultdict(int)
    for v in key.values():
        kinds[v["kind"]] += 1
    print(len(items), "items", dict(kinds), "in", batches, "batches")


def score(outdir):
    key = json.load(open(os.path.join(outdir, "key.json")))
    answers = {}
    for p in sorted(Path(outdir).glob("answers_*.json")):
        for a in json.load(open(p)):
            answers[a["item"]] = a
    report = []
    for iid, k in sorted(key.items()):
        a = answers.get(iid)
        if not a:
            report.append({"item": iid, **k, "outcome": "missing"})
            continue
        same = sorted(c for c, v in a["candidates"].items() if v["verdict"] == "same")
        unsure = sorted(c for c, v in a["candidates"].items() if v["verdict"] == "unsure")
        if k["kind"] in ("test", "movement"):
            outcome = ("agree" if same == [k["true"]] else
                       "agree+extra" if k["true"] in same else
                       "unsure" if k["true"] in unsure else "disagree")
        else:
            outcome = "agree" if not same else "false-positive"
        report.append({"item": iid, **k, "outcome": outcome, "same": same, "unsure": unsure,
                       "reason": a["candidates"].get(k["true"] or "", {}).get("reason", "") if k["true"] else
                       "; ".join(f"{c}: {v['reason']}" for c, v in a["candidates"].items() if v["verdict"] == "same")})
    json.dump(report, open(os.path.join(outdir, "scored.json"), "w"), ensure_ascii=False, indent=1)
    tally = defaultdict(int)
    for x in report:
        tally[(x["kind"], x["outcome"])] += 1
    print(dict(tally))


if __name__ == "__main__":
    if sys.argv[1] == "build":
        n = int(sys.argv[sys.argv.index("--batches") + 1]) if "--batches" in sys.argv else 10
        build(sys.argv[2], n)
    elif sys.argv[1] == "movements":
        build(sys.argv[2], 2, pairs=json.load(open(sys.argv[3])))
    else:
        score(sys.argv[2])
