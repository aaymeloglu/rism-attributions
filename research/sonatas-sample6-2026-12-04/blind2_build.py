"""Second blind round for the sixth sonatas sample, built after the Codex review (4 December 2026).

blind.py --new tests only the incipits a lead's search matched. The first round set the Basel Pleyel Rondo against
another Pleyel copy (RISM 1001353592) as a movement item and the reader was unsure; the review asked for the Rondo
against the Prague copy (RISM 550506662) that the Adagio matches. It is added here as a test item, with decoys
chosen as blind.py chooses them, plus two controls.

    uv run python research/sonatas-sample6-2026-12-04/blind2_build.py
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
import blind  # noqa: E402

PAIRS = [  # (anonymous source, composer, anonymous incipit, comparator, comparator incipit)
    ("400196013", "Pleyel, Ignace (1757-1831)", "1.3.1 Rondo Allegro", "550506662", "1.3.1 Rondo. Allegro"),
]

if __name__ == "__main__":
    out = ROOT / "research" / "sonatas-sample6-2026-12-04" / "blind2"
    b = blind.Builder(202612047, only=set(), controls=2, review="blind-2026-12-04f")
    for anon, comp, inc, src, sinc in PAIRS:
        e = b.leads[(anon, comp)]
        exclude = {anon, src} | set(e["sources"])
        a, true = blind.incipit(anon, inc), blind.incipit(src, sinc)
        assert a and true, (anon, inc, src, sinc)
        b.add("test", anon, a, true, exclude, comp, {"anon_incipit": inc, "match_source": src, "match_incipit": sinc})
    b.run()  # only=set(): no further tests, just the controls
    os.makedirs(out, exist_ok=True)
    json.dump(b.items, open(out / "batch_01.json", "w"), ensure_ascii=False, indent=1)
    json.dump(b.key, open(out / "key.json", "w"), ensure_ascii=False, indent=1)
    print(len(b.items), "items", {k: sum(v["kind"] == k for v in b.key.values()) for k in ("test", "control")})
