"""Third sonatas sample: 200 more anonymous sonatas, drawn at random (seed 202612033) from those the
first two samples (seed 2026, 100 sources; seed 20261203, 200 sources) left out, run through discover.py's search.

    uv run python research/sonatas-sample3-2026-12-03/discover_sample.py

Appends to runs/sonatas/results.json; data/genres.json records the genre as a sample of 500."""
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
first = set(random.Random(2026).sample(ids, 100))
rest = [i for i in ids if i not in first]
second = set(random.Random(20261203).sample(rest, 200))
with open("runs/sonatas/results.json") as f:
    results = json.load(f)
done = {r["id"] for r in results}
assert done == {rism.rid(i) for i in first | second}, "runs/sonatas/results.json is not the first two samples"
rest = [i for i in rest if i not in second]
sample = sorted(random.Random(202612033).sample(rest, 200))
with ThreadPoolExecutor(6) as ex:
    new = list(ex.map(discover.search_source, sample))
results = results + new
with open("runs/sonatas/results.json", "w") as f:
    json.dump(results, f, ensure_ascii=False, indent=1)
print("new sources", len(new), "with any candidate", sum(1 for r in new if r["candidates"]),
      "movements", sum(len(r["movements"]) for r in new), "total", len(results))
