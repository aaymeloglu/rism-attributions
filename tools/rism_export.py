"""RISM's monthly MARCXML export of all sources, reduced to one JSON line per source with incipits.

    uv run python tools/rism_export.py fetch     # download source-latest.xml.gz (about 540 MB)
    uv run python tools/rism_export.py parse     # write incipits.jsonl (about 320 MB)

Both files live in .cache/rism-export/ (not committed). Each line of incipits.jsonl is
{"id": "<RISM id>", "c": "<main creator>", "i": [{"n": "1.1.1", "g": clef, "k": key signature,
"t": time signature, "p": Plaine & Easie data, "m": voice}, ...]}. The export is CC BY (RISM);
see https://rism.digital/exports/. Tools use it to shortlist sources offline, then fetch each
shortlisted record through tools/rism.py, so verdicts still rest on the cached API records.
"""
import gzip
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, ".cache", "rism-export")
XML = os.path.join(DIR, "source-latest.xml.gz")
JSONL = os.path.join(DIR, "incipits.jsonl")
URL = "https://rism.digital/exports/source-latest.xml.gz"
NS = "{http://www.loc.gov/MARC21/slim}"
BAD = re.compile(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def fetch():
    os.makedirs(DIR, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "rism-attributions research script"})
    with urllib.request.urlopen(req, timeout=600) as r, open(XML + ".part", "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    os.replace(XML + ".part", XML)


def _events(f):
    pp = ET.XMLPullParser(events=("end",))
    for chunk in iter(lambda: f.read(1 << 20), b""):
        pp.feed(BAD.sub(b"", chunk))
        yield from pp.read_events()
    pp.close()
    yield from pp.read_events()


def parse():
    n = kept = 0
    with gzip.open(XML, "rb") as f, open(JSONL + ".part", "w") as out:
        for _, el in _events(f):
            if el.tag.replace(NS, "") != "record":
                continue
            rid, creator, incs = "", "", []
            for c in el:
                tag = c.get("tag")
                if tag == "001":
                    rid = c.text or ""
                elif tag == "100":
                    creator = next((s.text or "" for s in c if s.get("code") == "a"), creator)
                elif tag == "031":
                    d = {s.get("code"): (s.text or "") for s in c}
                    if d.get("p"):
                        incs.append({"n": f"{d.get('a', '')}.{d.get('b', '')}.{d.get('c', '')}", "g": d.get("g", ""),
                                     "k": d.get("n", ""), "t": d.get("o", ""), "p": d["p"], "m": d.get("m", "")})
            n += 1
            if incs:
                kept += 1
                out.write(json.dumps({"id": rid, "c": creator, "i": incs}, ensure_ascii=False) + "\n")
            el.clear()
    os.replace(JSONL + ".part", JSONL)
    print(n, "records,", kept, "with incipits")


def sources():
    """Iterate over the parsed export."""
    with open(JSONL) as f:
        for line in f:
            yield json.loads(line)


if __name__ == "__main__":
    {"fetch": fetch, "parse": parse}[sys.argv[1]]()
