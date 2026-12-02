"""Refresh data/genres.json: anonymous RISM sources with incipits per subject heading.

    python tools/genres.py

The subject list is the burndown order. A genre's "run" is the date its search was run
(set by hand when runs/<slug>/ is committed), and "searched" the number of sources searched when the
run covered only a sample; both are kept across refreshes. searched_slugs() lists the genres with a
run, in this order, for the tools that go through every searched genre.
"""
import json
import os
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(__file__))
import rism  # noqa: E402

SUBJECTS = ["Symphonies", "Concertos", "Sonatas", "Overtures", "Operas", "Masses", "Arias (voc.)"]


GENRES_JSON = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "genres.json")


def searched_slugs():
    with open(GENRES_JSON) as f:
        return [g["slug"] for g in json.load(f) if g.get("run")]


def count(subject):
    q = urllib.parse.quote(subject)
    url = f"{rism.ANONYMUS}/sources?rows=20&fq=has-incipits:true&fq=subjects:{q}"
    path = os.path.join(rism.CACHE, __import__("hashlib").md5(url.encode()).hexdigest() + ".json")
    if os.path.exists(path):
        os.remove(path)  # counts should be fresh
    return rism.get(url)["totalItems"]


def main():
    try:
        with open("data/genres.json") as f:
            old = {g["subject"]: g for g in json.load(f)}
    except FileNotFoundError:
        old = {}
    out = []
    for s in SUBJECTS:
        g = {"subject": s, "slug": s.lower().split(" (")[0].replace(" ", "-"), "anonymous_with_incipits": count(s)}
        for k in ("run", "searched"):
            if old.get(s, {}).get(k):
                g[k] = old[s][k]
        out.append(g)
    with open("data/genres.json", "w") as f:
        json.dump(out, f, indent=1)
    for g in out:
        print(g)


if __name__ == "__main__":
    main()
