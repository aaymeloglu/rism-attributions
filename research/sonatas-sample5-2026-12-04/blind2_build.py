"""Second blind round for the fifth sonatas sample, built after the Codex review (4 December 2026).

blind.py --new tests only the incipits a lead's search matched. The review found pairs outside that: the Brussels
Mascitti bass and Gavotte against the Rostock copy of op. 2 no. 9 (RISM 1001152605), which the search had not
returned, and the Pfeiffer finale against the Hamburg copy the anonymous record cites. They are added here as test
items, with decoys chosen as blind.py chooses them, plus two controls.

    uv run python research/sonatas-sample5-2026-12-04/blind2_build.py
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
    ("700008118", "Mascitti, Michele (1664c-1760)", "1.1.2", "1001152605", "1.1.2"),
    ("700008118", "Mascitti, Michele (1664c-1760)", "1.2.1 Gavotte. Allegro", "1001152605", "1.4.1 Gavotta Allegro"),
    ("469435400", "Pfeiffer, Johann (1697-1761)", "1.4.1 Allegro.", "450015035", "1.4.1 Allegro"),
]

if __name__ == "__main__":
    out = ROOT / "research" / "sonatas-sample5-2026-12-04" / "blind2"
    b = blind.Builder(202612046, only=set(), controls=2, review="blind-2026-12-04d")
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
