"""Jan LaRue's Thematic Identifier (A Catalogue of 18th-Century Symphonies, vol. I, 1988) as a second
source of attributions for anonymous symphonies and overtures.

    uv run python tools/larue.py fetch                     # download the text into .cache/larue/
    uv run python tools/larue.py crosscheck <out.json> [--baseline]   # LaRue against every match on the site;
                                                           # --baseline tries wrong keys, to estimate chance hits
    uv run python tools/larue.py search <slug>             # hits for unmatched sources -> runs/<slug>/larue.json

LaRue lists 16,547 first-violin incipits as note letters with repeat counts ("2D2FDEFGA..."),
without octave, rhythm or (inside the key) accidentals, each with its key, a composer number and
surname, or "ANON." and a library siglum. The text is on Indiana University Press's Manifold site
(publish.iupress.indiana.edu), licensed CC BY-NC-SA 4.0 there; it stays in .cache/larue/ and is
never committed. Committed files cite LaRue by line number, page and composer only.

A hit needs the anonymous copy's letters and a LaRue code to agree from the start over the whole
of the shorter one, at least MIN_LETTERS letters and MIN_DISTINCT notes once repeats are collapsed
(a tremolo of twelve Ds is not twelve letters of evidence), in a key the copy can be in: its label's
key, or the major or relative minor of its key signature. Only first-movement incipits (1.1.x) for
first violin, an unspecified part or a keyboard reduction are compared, with and without grace notes.

A LaRue hit is a name, not a match: LaRue gives no rhythm and no source for named entries. `search`
shortlists the composer's copies in RISM from the monthly export (tools/rism_export.py), by surname
and letters; leads.py turns a shortlisted copy into an ordinary lead, compared incipit by incipit.
"""
import collections
import difflib
import html
import json
import os
import re
import sys
import unicodedata
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pae  # noqa: E402
import rism  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "larue")
TEXT = "c2e76219-c511-458c-8724-15ce367be1da"
SECTION = "f355e6a5-e030-4b9c-8f04-cd3a6bcfc528"  # Thematic Identifier
URL = f"https://publish.iupress.indiana.edu/api/v1/texts/{TEXT}/relationships/text_sections/{SECTION}"
MIN_LETTERS, MIN_DISTINCT = 12, 8
GENRES = ("symphonies", "overtures")
VOICES = re.compile(r"^(|vl|vl ?1|vl ?I|vl 1 \w+|violino primo|pf|cemb|keyb|org|clav|fp)$", re.I)


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "research script", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    with open(os.path.join(CACHE, "thematic-identifier.json"), "w") as f:
        json.dump(data, f)


def expand(code):
    """'2D2FB//ADFA' -> 'DDFFBADFA': repeat counts written out; accidentals (N, $, #) and LaRue's
    '//' (see research/larue-2026-12-01.md) dropped."""
    out = []
    for n, letter in re.findall(r"(\d*)([A-G])", code.replace("//", "")):
        out.append(letter * (int(n) if n else 1))
    return "".join(out)


def entries():
    """LaRue's lines: {line, page, key, code, letters, composer_code, name, siglum}."""
    with open(os.path.join(CACHE, "thematic-identifier.json")) as f:
        body = json.load(f)["data"]["attributes"]["body"]
    out, page = [], None
    for chunk in re.split(r"(?=<p |<div )", body):
        m = re.search(r'data-epub-type="pagebreak"[^>]*title="(\d+)"|title="(\d+)" data-epub-type="pagebreak"', chunk)
        if m:
            page = int(m.group(1) or m.group(2))
        text = html.unescape(re.sub(r"<[^>]+>", " ", chunk))
        m = re.match(r"\s*(\d+)\s+([A-G][$#]?-?)\s*:\s*(\S+)\s+(\S+)\s*(.*?)\s*$", text)
        if not m:
            continue
        line, key, code, who, rest = m.groups()
        anon = who.startswith("ANON")
        out.append({"line": int(line), "page": page, "key": key, "code": code, "letters": expand(code),
                    "composer_code": "" if anon else who, "name": "" if anon else rest.strip(),
                    "siglum": rest.strip() if anon else ""})
    return out


# Keys as LaRue writes them: tonic letter, '$' or '#', '-' for minor.
SHARPS = ["C", "G", "D", "A", "E", "B", "F#", "C#"]
FLATS = ["C", "F", "B$", "E$", "A$", "D$", "G$", "C$"]
RELMINOR = {"C": "A-", "G": "E-", "D": "B-", "A": "F#-", "E": "C#-", "B": "G#-", "F#": "D#-", "C#": "A#-",
            "F": "D-", "B$": "G-", "E$": "C-", "A$": "F-", "D$": "B$-", "G$": "E$-", "C$": "A$-"}


def keys_from_signature(ks):
    ks = ks or ""
    n = len([c for c in ks[1:] if c in "ABCDEFG"]) if ks[:1] in "xb" else 0
    major = (SHARPS if ks[:1] == "x" else FLATS)[n] if n < 8 else None
    return {major, RELMINOR[major]} if major else set()


def key_from_label(label):
    m = re.search(r"–([A-G])([♭♯])? (major|minor)", label or "")
    if not m:
        return None
    return m.group(1) + {"♭": "$", "♯": "#"}.get(m.group(2) or "", "") + ("-" if m.group(3) == "minor" else "")


def first_violin_incipits(src):
    return [i for i in rism.incipits(src) if i["inc"].startswith("1.1.") and VOICES.match((i.get("voice") or "").strip())]


def collapsed(s):
    return len([c for k, c in enumerate(s) if k == 0 or s[k - 1] != c])


def agree(ours, theirs):
    """Letters agreeing from the start, if they agree over the whole of the shorter string; else 0."""
    n = min(len(ours), len(theirs))
    return n if n and ours[:n] == theirs[:n] else 0


def hits(src, index, keys=None):
    """LaRue lines matching a source's first-movement incipits: [{line, incipit, letters_agreeing}]."""
    incs = first_violin_incipits(src)
    if keys is None:
        keys = set()
        lab = key_from_label(rism.label(src))
        if lab:
            keys.add(lab)
        for i in incs:
            keys |= keys_from_signature(i["keysig"])
    found = {}
    for inc in incs:
        for graces in (False, True):
            ours = pae.letters(inc["data"], graces=graces)
            if len(ours) < MIN_LETTERS:
                continue
            for key in keys:
                for e in index.get((key, ours[0]), []):
                    n = agree(ours, e["letters"])
                    if n >= MIN_LETTERS and collapsed(ours[:n]) >= MIN_DISTINCT:
                        prev = found.get(e["line"])
                        if not prev or n > prev["letters_agreeing"]:
                            found[e["line"]] = {"line": e["line"], "incipit": inc["inc"], "letters_agreeing": n}
    return sorted(found.values(), key=lambda h: (-h["letters_agreeing"], h["line"]))


def build_index(es):
    index = collections.defaultdict(list)
    for e in es:
        if e["letters"]:
            index[(e["key"], e["letters"][0])].append(e)
    return index


def surname(name):
    """Comparable surname: LaRue writes umlauts as AE/OE/UE and ß as SS, so both sides are reduced
    to plain letters with those digraphs folded."""
    s = name.split(",")[0].split(" (")[0].replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().upper()
    s = re.sub(r"[^A-Z]", "", s)
    return re.sub(r"([AOU])E", r"\1", s)


def same_composer(larue_name, rism_name):
    a, b = surname(larue_name), surname(rism_name)
    if not a or not b:
        return False
    return a == b or a.startswith(b) or b.startswith(a) or difflib.SequenceMatcher(None, a, b).ratio() >= 0.85


def describe(e):
    """What committed files may say about a LaRue line: a citation, not its incipit."""
    return {"line": e["line"], "page": e["page"], "key": e["key"], "composer_code": e["composer_code"],
            "name": e["name"], "siglum": e["siglum"]}


def site_records():
    with open(os.path.join(ROOT, "data", "attributions.json")) as f:
        return [r for r in json.load(f) if r["genre"] in GENRES and r["verdict"] in ("confirmed", "probable")]


def lead_names(record):
    return [(l.get("identity") or l["composer"]) for l in record["leads"] if l["verdict"] == record["verdict"]]


def crosscheck(out_path, baseline=False):
    """For each confirmed or probable copy: does LaRue name our composer, someone else, or list a copy
    anonymously? baseline=True shifts each copy to a wrong key, to estimate chance hits."""
    es = entries()
    by_line = {e["line"]: e for e in es}
    index = build_index(es)
    allkeys = sorted({e["key"] for e in es})
    rows = []
    for r in site_records():
        src = rism.source(r["id"])
        keys = None
        if baseline:
            own = {key_from_label(r["label"])} | set().union(*[keys_from_signature(i["keysig"]) for i in first_violin_incipits(src)] or [set()])
            keys = {k for k in allkeys if k not in own and k[0] not in {o[0] for o in own if o}}
        found = hits(src, index, keys)
        named = [by_line[h["line"]] for h in found if by_line[h["line"]]["name"]]
        ours = lead_names(r)
        agree_ = [e for e in named if any(same_composer(e["name"], n) for n in ours)]
        other = [e for e in named if not any(same_composer(e["name"], n) for n in ours)]
        anon = [by_line[h["line"]] for h in found if not by_line[h["line"]]["name"]]
        outcome = ("agrees" if agree_ else "other composer" if other else "anonymous only" if anon else "no hit") if found else "no hit"
        rows.append({"id": r["id"], "genre": r["genre"], "verdict": r["verdict"], "composers": ours,
                     "prior": r["leads"][0]["prior"], "outcome": outcome,
                     "hits": [{**describe(by_line[h["line"]]), "incipit": h["incipit"], "letters_agreeing": h["letters_agreeing"]} for h in found]})
    with open(out_path, "w") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)
    print(collections.Counter(r["outcome"] for r in rows))


def search(slug):
    """LaRue hits for the genre's anonymous sources that have no confirmed or probable match, and for
    each named hit the composer's copies in RISM whose first-movement letters agree (from the export).
    Writes runs/<slug>/larue.json: citations and RISM ids only."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import rism_export
    es = entries()
    by_line = {e["line"]: e for e in es}
    index = build_index(es)
    with open(os.path.join(ROOT, "runs", slug, "results.json")) as f:
        results = json.load(f)
    with open(os.path.join(ROOT, "data", "attributions.json")) as f:
        settled = {r["id"] for r in json.load(f) if r["verdict"] in ("confirmed", "probable")}
    rows = []
    for r in results:
        if r["id"] in settled:
            continue
        src = rism.source(r["id"])
        if rism.creator(src) != "Anonymus":
            continue
        found = hits(src, index)
        if found:
            rows.append({"anon": r["id"], "label": r["label"], "hits": found})
    wanted = collections.defaultdict(list)  # surname -> [(row, hit)]
    for row in rows:
        for h in row["hits"]:
            e = by_line[h["line"]]
            if e["name"]:
                wanted[surname(e["name"])].append((row, h))
    letters_of = {row["anon"]: {i["inc"]: (pae.letters(i["data"]), pae.letters(i["data"], graces=True))
                                for i in first_violin_incipits(rism.source(row["anon"]))} for row in rows}
    for s in rism_export.sources():
        if s["c"] in ("Anonymus", "") or surname(s["c"]) not in wanted:
            continue
        theirs = [pae.letters(i["p"]) for i in s["i"] if i["n"].startswith("1.1.")]
        for row, h in wanted[surname(s["c"])]:
            ours = letters_of[row["anon"]].get(h["incipit"], ("", ""))
            if any(agree(o, t) >= MIN_LETTERS for o in ours for t in theirs) and s["id"] != row["anon"]:
                h.setdefault("rism_copies", []).append({"id": rism.rid(s["id"]), "composer": s["c"]})
    out = []
    for row in rows:
        out.append({"anon": row["anon"], "label": row["label"],
                    "hits": [{**describe(by_line[h["line"]]), "incipit": h["incipit"], "letters_agreeing": h["letters_agreeing"],
                              "rism_copies": sorted(h.get("rism_copies", []), key=lambda c: c["id"])} for h in row["hits"]]})
    with open(os.path.join(ROOT, "runs", slug, "larue.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    named = [h for row in out for h in row["hits"] if h["name"]]
    print(slug, len(results), "sources;", len(out), "unmatched with a LaRue hit;",
          sum(any(h["name"] for h in row["hits"]) for row in out), "with a named hit;",
          sum(len({h["name"] for h in row["hits"] if h["name"]}) == 1 for row in out), "with one named composer;",
          sum(any(h["rism_copies"] for h in row["hits"] if h["name"]) for row in out), "with a RISM copy of the named composer;",
          len(named), "named hits")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "fetch":
        fetch()
    elif cmd == "crosscheck":
        crosscheck(sys.argv[2], baseline="--baseline" in sys.argv)
    elif cmd == "search":
        search(sys.argv[2])
