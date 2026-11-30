"""Rewrite the "Results so far" table and the multi-incipit sentence in README.md from
data/attributions.json, so the README cannot drift from the site.

    python tools/readme_table.py
"""
import collections
import datetime
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _prefix(label):
    return label.split(" ")[0].rsplit(".", 1)[0]


def movements_matched(lead):
    """Same count as the site (docs/_build_site.py)."""
    hit = [p for p in lead.get("incipits", []) if p.get("counts")]
    per_copy = {}
    for p in hit:
        if p.get("match"):
            per_copy.setdefault(p["match"]["source"], set()).add(_prefix(p["match"]["incipit"]))
    return max([len({_prefix(p["incipit"]) for p in hit})] + [len(v) for v in per_copy.values()])
GENRES = ["symphonies", "concertos", "operas", "overtures"]


def main():
    data = json.loads((ROOT / "data" / "attributions.json").read_text())
    searched = {g["slug"]: g["anonymous_with_incipits"] for g in json.loads((ROOT / "data" / "genres.json").read_text())}
    rows = collections.defaultdict(collections.Counter)
    for r in data:
        c, lead = rows[r["genre"]], r["leads"][0]
        c["reviewed"] += 1
        c[r["verdict"]] += 1
        if r["verdict"] != "confirmed":
            continue
        if lead["prior"] == "new":
            c["new_secure" if lead["attribution"] == "secure" else "new_qualified"] += 1
        elif lead["prior"] == "title-names-work":
            c["title"] += 1
        else:
            c["noted"] += 1
        if movements_matched(lead) >= 2:
            c["multi"] += 1

    def line(label, key):
        return f"| {label} | " + " | ".join(str(rows[g][key]) for g in GENRES) + " |"

    table = ["| | Symphonies | Concertos | Operas | Overtures |", "|---|---|---|---|---|",
             "| Anonymous sources with incipits searched | " + " | ".join(f"{searched[g]:,}" for g in GENRES) + " |",
             line("Anonymous sources with a lead, reviewed", "reviewed"),
             line("Same music as an attributed copy", "confirmed"),
             line("of which new, with a single unqualified attribution", "new_secure"),
             line("of which new, but the composer is disputed, uncertain, shared, a bare surname, a modern copy or a compilation", "new_qualified"),
             line("of which the anonymous title already names the work (one known composer)", "title"),
             line("of which already noted in RISM", "noted"),
             line("Probably the same music (transposed, arranged, partial, or part of a vocal work)", "probable"),
             line("Unresolved", "unresolved"), line("Rejected", "rejected")]
    path = ROOT / "README.md"
    s = path.read_text()
    start = s.index("## Results so far")
    end = s.index("\n\n", s.index("| Rejected", start))
    today = datetime.date.today()
    s = s[:start] + f"## Results so far ({today.day} {today:%B %Y})\n\n" + "\n".join(table) + s[end:]
    m = {g: rows[g]["multi"] for g in GENRES}
    s = re.sub(r"\d+ symphony, \d+ concerto, \d+ opera and \d+ overture\nmatches",
               f"{m['symphonies']} symphony, {m['concertos']} concerto, {m['operas']} opera and {m['overtures']} overture\nmatches", s)
    path.write_text(s)


if __name__ == "__main__":
    main()
