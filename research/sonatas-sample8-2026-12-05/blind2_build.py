"""Second blind round for the eighth sonatas sample, built after the Codex review (5 December 2026).

The Matlock sonata's second movement (1.2.1, Allegro, 6/8) is encoded in chords, so the automatic comparison did not
count it and the first round left it out. Here it is read against the Giga of the Chelleri print (Dresden) and of
the Beuron copy headed Keller. Two controls.

    uv run python research/sonatas-sample8-2026-12-05/blind2_build.py
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
import blind  # noqa: E402

PAIRS = [  # (anonymous source, composer prefix, anonymous incipit, comparator, comparator incipit)
    ("1001311590", "Chelleri", "1.2.1 Allegro", "212001827", "1.2.1 Giga."),
    ("1001311590", "Keller", "1.2.1 Allegro", "1001323260", "1.2.1 Giga"),
]

if __name__ == "__main__":
    out = ROOT / "research" / "sonatas-sample8-2026-12-05" / "blind2"
    b = blind.Builder(202612051, only=set(), controls=2, review="blind-2026-12-05b")
    for anon, prefix, inc, src, sinc in PAIRS:
        comp = next(c for (a, c) in b.leads if a == anon and c.startswith(prefix))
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
