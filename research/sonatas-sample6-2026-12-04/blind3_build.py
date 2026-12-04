"""Third blind round for the sixth sonatas sample, built after the Codex review (4 December 2026).

blind.py --new tests only leads not already documented. The Kalkbrenner lead is labelled anonymous-record because the
anonymous record has a doubtful 'Kalkbrenner?', but RISM links that name to Friedrich Kalkbrenner and the match is to
his father Christian's op. 2 no. 3; its three movement pairs are read blind here, with two controls.

    uv run python research/sonatas-sample6-2026-12-04/blind3_build.py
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
    ("450102537", "Kalkbrenner, Christian (1755-1806)", "1.1.1 Allegro moderato", "1001155065", "1.1.1 Allegro | moderato."),
    ("450102537", "Kalkbrenner, Christian (1755-1806)", "1.2.1 Minuetto.", "1001155065", "1.2.1 Minuetto."),
    ("450102537", "Kalkbrenner, Christian (1755-1806)", "1.3.1 Rondo. Scherzando", "1001155065", "1.3.1 Rondo | scherzando."),
]

if __name__ == "__main__":
    out = ROOT / "research" / "sonatas-sample6-2026-12-04" / "blind3"
    b = blind.Builder(202612048, only=set(), controls=2, review="blind-2026-12-04g")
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
