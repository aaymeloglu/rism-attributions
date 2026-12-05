"""Eighth sonatas sample: 200 more anonymous sonatas, drawn at random (seed 20261205) from those the
first seven samples (seed 2026, 100 sources; seed 20261203, 200; seed 202612033, 200; seed 20261204, 200;
seed 202612045, 200; seed 202612046, 200; seed 202612047, 200) left
out, run through discover.py's search.

    uv run python research/sonatas-sample8-2026-12-05/discover_sample.py

Appends to runs/sonatas/results.json; data/genres.json records the genre as a sample of 1,500."""
import json
import os
import random
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.chdir(ROOT)
import discover  # noqa: E402
import rism  # noqa: E402

ids = sorted(rism.anonymous_sources("Sonatas"))
print(len(ids), "anonymous sonatas with incipits", flush=True)
taken = set()
rest = ids
for seed, n in ((2026, 100), (20261203, 200), (202612033, 200), (20261204, 200), (202612045, 200), (202612046, 200), (202612047, 200)):
    drawn = set(random.Random(seed).sample(rest, n))
    taken |= drawn
    rest = [i for i in rest if i not in drawn]
with open("runs/sonatas/results.json") as f:
    results = json.load(f)
assert {r["id"] for r in results} == {rism.rid(i) for i in taken}, "runs/sonatas/results.json is not the first seven samples"
sample = sorted(random.Random(20261205).sample(rest, 200))
with ThreadPoolExecutor(6) as ex:
    new = list(ex.map(discover.search_source, sample))
results = results + new
with open("runs/sonatas/results.json", "w") as f:
    json.dump(results, f, ensure_ascii=False, indent=1)
print("new sources", len(new), "with any candidate", sum(1 for r in new if r["candidates"]),
      "movements", sum(len(r["movements"]) for r in new), "total", len(results))
