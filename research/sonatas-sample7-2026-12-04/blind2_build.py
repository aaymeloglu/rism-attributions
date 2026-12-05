"""Second blind round for the seventh sonatas sample, built after the Codex review (4 December 2026).

The first round's movement item for the Jommelli Larghetto set it against the Stuttgart trio's same-numbered
incipit, an Allegro: the London print puts the Larghetto second, Stuttgart first. Here it is read against the
Stuttgart Larghetto. The Vschejanski Andante, which the automatic comparison did not count (Sarnen encodes F and C
sharp, Bratislava none), is read against the Bratislava Andante. Two controls.

    uv run python research/sonatas-sample7-2026-12-04/blind2_build.py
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
    ("1001355327", "Jommelli, Niccolò (1714-1774)", "1.2.1 [at left of the 12th stave:] Larghetto", "1001358821", "1.1.1 Larghetto"),
    ("400112629", None, "1.3.1 Andante gratioso", "1001360462", "1.3.1 Andante Gratioso"),
]

if __name__ == "__main__":
    out = ROOT / "research" / "sonatas-sample7-2026-12-04" / "blind2"
    b = blind.Builder(202612049, only=set(), controls=2, review="blind-2026-12-04i")
    for anon, comp, inc, src, sinc in PAIRS:
        if comp is None:
            comp = next(c for (a, c) in b.leads if a == anon and c.startswith("Vschejanski"))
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
