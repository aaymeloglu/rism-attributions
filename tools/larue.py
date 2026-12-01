"""Jan LaRue's Thematic Identifier (A Catalogue of 18th-Century Symphonies, vol. I, 1988) as a second
source of attributions for anonymous symphonies and overtures.

    uv run python tools/larue.py fetch                     # download the text into .cache/larue/
    uv run python tools/larue.py crosscheck <out.json> [--baseline]   # LaRue against every match on the site;
                                                           # --baseline tries wrong keys, to estimate chance hits
    uv run python tools/larue.py search <slug>             # hits for unmatched sources -> runs/<slug>/larue.json

LaRue lists 16,558 first-violin incipits as note letters with repeat counts (an invented example:
"3GBDC2B" stands for G G G B D C B B),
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
VOICES = re.compile(r"^(|i|vl|vl ?1|vl ?I|vn\.? ?I|vl 1 \w+|violino primo|pf|cemb|hpcd|keyb|org|clav|fp)$", re.I)


INDEX = "507978a9-7383-4663-9b11-85c2eb60a7b5"  # composer index: code -> full name


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    for section, name in ((SECTION, "thematic-identifier.json"), (INDEX, "index.json")):
        url = f"https://publish.iupress.indiana.edu/api/v1/texts/{TEXT}/relationships/text_sections/{section}"
        req = urllib.request.Request(url, headers={"User-Agent": "research script", "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.load(r)
        with open(os.path.join(CACHE, name), "w") as f:
            json.dump(data, f)


def composers():
    """LaRue's composer numbers resolved through his index: {"S785": "STAMITZ, Anton (1754-c.1820)"}."""
    with open(os.path.join(CACHE, "index.json")) as f:
        body = json.load(f)["data"]["attributes"]["body"]
    out = {}
    for line in html.unescape(re.sub(r"<[^>]+>", "\n", body)).split("\n"):
        for m in re.finditer(r"^(.*?)\s+([A-Z]\d{3})(?=[;.,]|$)", line.strip()):
            out[m.group(2)] = m.group(1).strip().rstrip(",")
    return out


def expand(code):
    """LaRue's letters with repeat counts written out, accidentals (N, $, #) dropped:
    an invented example, '3GBD2C' -> 'GGGBDCC'. A count with no letter after it is ignored."""
    return "".join(letter * (int(n) if n else 1) for n, letter in re.findall(r"(\d*)([A-G])", code))


def entries():
    """LaRue's lines, one per section: {line, page, key, letters, section, composer_code, name, siglum}.

    A line can hold a slow introduction and the fast section after '//', the second sometimes with
    its own key ('KEY : ...'); each section is its own entry, since an anonymous copy may encode
    either. A line with a composer number and no name keeps the number; `name` is the full name from
    LaRue's index ("STAMITZ, Anton (1754-c.1820)"), or the printed surname if the index lacks the number."""
    with open(os.path.join(CACHE, "thematic-identifier.json")) as f:
        body = json.load(f)["data"]["attributes"]["body"]
    names = composers()
    out, page = [], 1
    for chunk in re.split(r"(?=<p |<div )", body):
        m = re.search(r'id="page_(\d+)"', chunk)
        if m and "pagebreak" in chunk:
            page = int(m.group(1))
            continue
        m = re.search(r'<span class="no(?:-\w+)?">(\d+)</span>(.*)<span style="word-spacing: 1em">\s*(.*?)</span>(.*?)</p>', chunk, re.S)
        if not m:
            continue
        # The composer field is the last styled span; an earlier one is an OCR glitch inside the code.
        line, who = int(m.group(1)), m.group(3).strip()
        text = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).replace(" ", "")
        text = re.sub(r"([A-G][$#]?-?):", r" \1 : ", text)  # restore 'KEY :' separators
        rest = html.unescape(re.sub(r"<[^>]+>", "", m.group(4))).strip()
        anon = who.startswith("ANON")
        sections = text.split("//")
        key = None
        for k, sec in enumerate(sections):
            km = re.match(r"\s*([A-G]\s*[$#]?\s*-?)\s*:\s*(.*)$", sec)
            if km:
                key, sec = re.sub(r"\s", "", km.group(1)), km.group(2)
            if key is None:
                break
            if not expand(sec):
                continue
            out.append({"line": line, "page": page, "key": key, "letters": expand(sec), "section": k + 1,
                        "composer_code": "" if anon else who,
                        "name": "" if anon else names.get(who, rest or who),
                        "siglum": rest if anon else ""})
    return out


# Keys as LaRue writes them: tonic letter, '$' or '#', '-' for minor.
SHARPS = ["C", "G", "D", "A", "E", "B", "F#", "C#"]
FLATS = ["C", "F", "B$", "E$", "A$", "D$", "G$", "C$"]
RELMINOR = {"C": "A-", "G": "E-", "D": "B-", "A": "F#-", "E": "C#-", "B": "G#-", "F#": "D#-", "C#": "A#-",
            "F": "D-", "B$": "G-", "E$": "C-", "A$": "F-", "D$": "B$-", "G$": "E$-", "C$": "A$-"}


def keys_from_signature(ks):
    """Major and relative minor of a key signature in Plaine & Easie ('xFC', 'bBE', 'n' or '');
    an unrecognised signature gives no key."""
    ks = (ks or "").strip()
    if ks in ("", "n"):
        return {"C", "A-"}
    if not re.fullmatch(r"[xb][A-G]{1,7}", ks):
        return set()
    major = (SHARPS if ks[0] == "x" else FLATS)[len(ks) - 1]
    return {major, RELMINOR[major]}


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
    """LaRue lines matching a source's first-movement incipits: [{line, incipit, letters_agreeing}].
    Each incipit is tried in the label's key and its own key signature's major and relative minor."""
    incs = first_violin_incipits(src)
    lab = key_from_label(rism.label(src))
    found = {}
    for inc in incs:
        inc_keys = keys if keys is not None else ({lab} if lab else set()) | keys_from_signature(inc["keysig"])
        for graces in (False, True):
            ours = pae.letters(inc["data"], graces=graces)
            if len(ours) < MIN_LETTERS:
                continue
            for key in inc_keys:
                for e in index.get((key, ours[0]), []):
                    n = agree(ours, e["letters"])
                    if n >= MIN_LETTERS and collapsed(ours[:n]) >= MIN_DISTINCT:
                        k = (e["line"], e["section"])
                        if k not in found or n > found[k]["letters_agreeing"]:
                            found[k] = {"line": e["line"], "section": e["section"], "incipit": inc["inc"], "letters_agreeing": n}
    return sorted(found.values(), key=lambda h: (-h["letters_agreeing"], h["line"], h["section"]))


def build_index(es):
    index = collections.defaultdict(list)
    for e in es:
        if e["letters"]:
            index[(e["key"], e["letters"][0])].append(e)
    return index


def surname(name):
    """Comparable surname: LaRue writes umlauts as AE/OE/UE and ß as SS, so both sides are reduced
    to plain letters with those digraphs folded."""
    sur = name.split(",")[0].split(" (")[0].replace("ß", "ss")
    sur = unicodedata.normalize("NFKD", sur).encode("ascii", "ignore").decode().upper()
    return re.sub(r"([AOU])E", r"\1", re.sub(r"[^A-Z]", "", sur))


def given(name):
    """Given names, normalised ('Bach, Johann Christian (1735-1782)' -> ['JOHANN', 'CHRISTIAN']); a
    religious suffix after a second comma (', OSPPE') is ignored."""
    rest = name.split(",")[1] if "," in name else ""
    rest = unicodedata.normalize("NFKD", rest.split("(")[0]).encode("ascii", "ignore").decode().upper()
    return [w.rstrip(".") for w in re.findall(r"[A-Z][A-Z.]*", rest)]


SUFFIX = re.compile(r",\s*(Sr|Jr|Sen|Jun|the elder|the younger)\b", re.I)


def same_composer(larue_name, rism_name):
    """Same surname (allowing LaRue's spellings) and given names that do not contradict each other,
    word by word, an initial matching a full name: LaRue's index tells Anton from Johann Stamitz and
    Johann Georg from Johann Christian Röllig."""
    a, b = surname(larue_name), surname(rism_name)
    if not a or not b:
        return False
    if not (a == b or difflib.SequenceMatcher(None, a, b).ratio() >= 0.85):
        return False
    sa, sb = SUFFIX.search(larue_name), SUFFIX.search(rism_name)
    if sa and sb and sa.group(1)[0].lower() != sb.group(1)[0].lower():
        return False  # Thomas Linley Sr. and Jr.
    for x, y in zip(given(larue_name), given(rism_name)):
        # an initial, a spelling variant (David/Davide) or an OCR slip in LaRue's text (Cari/Carl)
        if not (x == y or (min(len(x), len(y)) == 1 and x[0] == y[0]) or x.startswith(y) or y.startswith(x)
                or difflib.SequenceMatcher(None, x, y).ratio() >= 0.75):
            return False
    return True


def describe(e):
    """What committed files may say about a LaRue line: a citation, not its incipit."""
    return {"line": e["line"], "section": e["section"], "page": e["page"], "key": e["key"],
            "composer_code": e["composer_code"], "name": e["name"], "siglum": e["siglum"]}


def site_records():
    with open(os.path.join(ROOT, "data", "attributions.json")) as f:
        return [r for r in json.load(f) if r["genre"] in GENRES and r["verdict"] in ("confirmed", "probable")]


def lead_names(record):
    return [(l.get("identity") or l["composer"]) for l in record["leads"] if l["verdict"] == record["verdict"]]


def crosscheck(out_path, baseline=False):
    """For each confirmed or probable copy: does LaRue name our composer, someone else, or list a copy
    anonymously? baseline=True shifts each copy to a wrong key, to estimate chance hits."""
    es = entries()
    by = {(e["line"], e["section"]): e for e in es}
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
        named = [by[(h["line"], h["section"])] for h in found if by[(h["line"], h["section"])]["name"]]
        ours = lead_names(r)
        agree_ = [e for e in named if any(same_composer(e["name"], n) for n in ours)]
        other = [e for e in named if not any(same_composer(e["name"], n) for n in ours)]
        anon = [by[(h["line"], h["section"])] for h in found if not by[(h["line"], h["section"])]["name"]]
        # Both kinds of named hit are kept: LaRue may list the opening under ours and under someone else.
        outcome = ("agrees, other names too" if agree_ and other else "agrees" if agree_ else "other composer" if other
                   else "anonymous only" if anon else "no hit")
        rows.append({"id": r["id"], "genre": r["genre"], "verdict": r["verdict"], "composers": ours,
                     "prior": r["leads"][0]["prior"], "outcome": outcome,
                     "hits": [{**describe(by[(h["line"], h["section"])]), "incipit": h["incipit"], "letters_agreeing": h["letters_agreeing"]} for h in found]})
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
    by = {(e["line"], e["section"]): e for e in es}
    index = build_index(es)
    with open(os.path.join(ROOT, "runs", slug, "results.json")) as f:
        results = json.load(f)
    # Sources matched through LaRue stay in: dropping them would leave their verdicts without leads.
    larue_matched = set()
    leads_path = os.path.join(ROOT, "runs", slug, "leads.json")
    if os.path.exists(leads_path):
        with open(leads_path) as f:
            larue_matched = {e["anon"] for e in json.load(f) if e.get("rule") == "LaRue"}
    previous = os.path.join(ROOT, "runs", slug, "larue.json")
    if os.path.exists(previous):
        with open(previous) as f:
            larue_matched |= {row["anon"] for row in json.load(f) if any(h.get("rism_copies") for h in row["hits"])}
    with open(os.path.join(ROOT, "data", "attributions.json")) as f:
        settled = {r["id"] for r in json.load(f) if r["verdict"] in ("confirmed", "probable")} - larue_matched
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
    wanted = collections.defaultdict(list)  # surname -> [(row, hit, LaRue's full name)]
    for row in rows:
        for h in row["hits"]:
            e = by[(h["line"], h["section"])]
            if e["name"]:
                wanted[surname(e["name"])].append((row, h, e["name"]))
    letters_of = {row["anon"]: {i["inc"]: (pae.letters(i["data"]), pae.letters(i["data"], graces=True))
                                for i in first_violin_incipits(rism.source(row["anon"]))} for row in rows}
    for s in rism_export.sources():
        if s["c"] in ("Anonymus", "") or surname(s["c"]) not in wanted:
            continue
        theirs = [pae.letters(i["p"], graces=g) for i in s["i"] if i["n"].startswith("1.1.") for g in (False, True)]
        # Copies are shortlisted by surname: homonyms (the Stamitzes, the Bachs) are confused in the
        # sources themselves, so a copy under another given name is still worth comparing; the note
        # says which name LaRue gives.
        for row, h, name in wanted[surname(s["c"])]:
            ours = letters_of[row["anon"]].get(h["incipit"], ("", ""))
            if any(agree(o, t) >= MIN_LETTERS for o in ours for t in theirs) and s["id"] != row["anon"]:
                h.setdefault("rism_copies", []).append({"id": rism.rid(s["id"]), "composer": s["c"]})
    out = []
    for row in rows:
        out.append({"anon": row["anon"], "label": row["label"],
                    "hits": [{**describe(by[(h["line"], h["section"])]), "incipit": h["incipit"], "letters_agreeing": h["letters_agreeing"],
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
