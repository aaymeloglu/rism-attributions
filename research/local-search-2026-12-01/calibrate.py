"""Calibration of the local search's lead cut on the sources that already have reviewed verdicts.

    uv run python research/local-search-2026-12-01/calibrate.py [--write]

For every anonymous source with a confirmed or rejected lead (leaving out the sources the local search
itself produced leads for, listed in runs/<slug>/local.json), runs tools/local_search.py with RISM's
own candidates left out, applies leads.py's quick rule and full comparison to the local candidates
alone, and records whether each lead names the confirmed composer, a rejected one, or another.
Prints retrieval recall (is the confirmed, or a rejected, composer among the local candidates at all)
and the lead counts; with --write, replaces calibration.json beside this file. Scoring is by surname, so
a namesake (a bare 'Toeschi' for Carl Joseph Toeschi) counts as the confirmed composer.
"""
import collections
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
import leads as L  # noqa: E402
import local_search as LS  # noqa: E402
import rism  # noqa: E402


def surname(n):
    n = unicodedata.normalize("NFKD", n.split(",")[0].split(" (")[0]).encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z]", "", n)


def main():
    A = {r["id"]: r for r in json.load(open(os.path.join(HERE, "..", "..", "data", "attributions.json")))}
    own = set()
    for g in LS.GENRES:
        path = os.path.join(LS.ROOT, "runs", g, "local.json")
        if os.path.exists(path):
            own |= {row["anon"] for row in json.load(open(path))["sources"]}
    reviewed = {k: v for k, v in A.items() if k not in own and any(l["verdict"] in ("confirmed", "rejected") for l in v["leads"])}
    targets = {r["id"]: r for g in LS.GENRES for r in LS.anonymous_sources(g) if r["id"] in reviewed}
    found = LS.search(list(targets.values()))
    recall = collections.Counter()
    for aid in targets:
        local = {surname(h["composer"]) for h in found.get(aid, {}).values()}
        for l in reviewed[aid]["leads"]:
            if l["verdict"] in ("confirmed", "rejected"):
                recall[(l["verdict"], surname(l.get("identity") or l["composer"]) in local)] += 1
    print("retrieval: confirmed composer among the local candidates for", recall[("confirmed", True)], "of",
          recall[("confirmed", True)] + recall[("confirmed", False)], "confirmed leads; rejected composer for",
          recall[("rejected", True)], "of", recall[("rejected", True)] + recall[("rejected", False)], "rejected leads")
    L.candidate_incipits = lambda cid: LS.EXPORT_INCIPITS.get(cid) or rism.incipits(rism.source(cid))
    rows = []
    for aid, r in targets.items():
        if not found.get(aid):
            continue
        got = LS.decide({**r, "candidates": []}, found[aid])
        conf = {surname(l.get("identity") or l["composer"]) for l in reviewed[aid]["leads"] if l["verdict"] == "confirmed"}
        rej = {surname(l.get("identity") or l["composer"]) for l in reviewed[aid]["leads"] if l["verdict"] == "rejected"}
        for lead in got:
            s = surname(lead["composer"])
            rows.append({"anon": aid, "composer": lead["composer"],
                         "k": "confirmed" if s in conf else "rejected" if s in rej else "other",
                         "notes": max(found[aid][c]["notes"] for c in lead["sources"] if c in found[aid]),
                         "mov": len(lead["matched"]), "copies": len(lead["sources"]), "nleads": len(got), "src": lead["sources"][0]})
    if "--write" in sys.argv:
        json.dump(rows, open(os.path.join(HERE, "calibration.json"), "w"), ensure_ascii=False, indent=0)
    print(len(rows), "leads", dict(collections.Counter(r["k"] for r in rows)))
    for name, keep in [("all", lambda r: True), ("one composer", lambda r: r["nleads"] == 1),
                       (f">= {LS.LEAD_NOTES} notes, one composer", lambda r: r["notes"] >= LS.LEAD_NOTES and r["nleads"] == 1)]:
        kept = [r for r in rows if keep(r)]
        print(f"{name}: {sum(r['k'] == 'confirmed' for r in kept)} of {len(kept)} name the confirmed composer")


if __name__ == "__main__":
    main()
