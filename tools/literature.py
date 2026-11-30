"""Input files for the literature check (prompts/literature-check.md).

    uv run python tools/literature.py groups <outdir> [--size 25] [--all]

Writes group_N.json files, one entry per confirmed match not noted in RISM: the anonymous copy,
the composer, the verdict note and each matched attributed copy with the literature RISM cites
for it. Without --all, copies that already have an entry in a research/*/literature-check.json
are skipped, so a new genre's matches can be checked without redoing the old ones.
"""
import glob
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rism  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def entry(r, lead):
    comps = sorted({p["match"]["source"] for p in lead["incipits"] if p.get("counts") and p.get("match")})
    info = []
    for c in comps:
        src = rism.source(c)
        refs = re.findall(r"<i>([^<]{5,160})</i>\.?[^\[]*\[([^\]]{2,60})\]",
                          json.dumps(src.get("referencesNotes", {}), ensure_ascii=False))
        info.append({"id": c, "label": rism.label(src), "references": [f"{a} [{b}]" for a, b in refs][:5]})
    return {"anon_id": r["id"], "genre": r["genre"], "anon_label": r["label"], "composer": lead["composer"],
            "attribution": lead["attribution"], "note": lead["note"], "comparators": info}


def groups(outdir, size=25, everything=False):
    done = set()
    if not everything:
        for p in glob.glob(str(ROOT / "research" / "*" / "literature-check.json")):
            done |= {(x["anon_id"], x["composer"]) for x in json.load(open(p))}
    rows = json.load(open(ROOT / "data" / "attributions.json"))
    todo = [entry(r, l) for r in rows for l in r["leads"]
            if l["verdict"] == "confirmed" and l["prior"] == "new" and (r["id"], l["composer"]) not in done]
    todo.sort(key=lambda e: e["composer"])
    os.makedirs(outdir, exist_ok=True)
    for k in range(0, len(todo), size):
        with open(os.path.join(outdir, f"group_{k // size + 1}.json"), "w") as f:
            json.dump(todo[k:k + size], f, ensure_ascii=False, indent=1)
    print(len(todo), "entries in", -(-len(todo) // size) if todo else 0, "groups")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] != "groups":
        sys.exit(__doc__)
    size = int(sys.argv[sys.argv.index("--size") + 1]) if "--size" in sys.argv else 25
    groups(sys.argv[2], size, "--all" in sys.argv)
