"""Pilot: 100 anonymous sonatas, chosen at random (seed 2026), run through discover.py's search.

    uv run python research/sonatas-pilot-2026-12-01/discover_sample.py

Writes runs/sonatas-pilot/results.json (not committed: the pilot stays off the site until it is
reviewed and wanted)."""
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

ids = rism.anonymous_sources("Sonatas")
print(len(ids), "anonymous sonatas with incipits", flush=True)
sample = sorted(random.Random(2026).sample(sorted(ids), 100))
with ThreadPoolExecutor(6) as ex:
    results = list(ex.map(discover.search_source, sample))
os.makedirs("runs/sonatas-pilot", exist_ok=True)
with open("runs/sonatas-pilot/results.json", "w") as f:
    json.dump(results, f, ensure_ascii=False, indent=1)
print("sources", len(results), "with any candidate", sum(1 for r in results if r["candidates"]),
      "movements", sum(len(r["movements"]) for r in results))
