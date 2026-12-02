"""Plaine & Easie incipits to a readable note list with pitch and rhythm, via Verovio.

pae.py keeps only pitch. A reviewer comparing two openings also needs durations, ties, rests
and grace notes, so this renders each incipit through Verovio (the same engine the site uses)
and lists the sounding notes bar by bar, e.g. "| C4 q  C4 h  C4 q~ | C4 h ...".
"""
import json
import re
import xml.etree.ElementTree as ET

import verovio

from pae import expand_repeats

MEI = "{http://www.music-encoding.org/ns/mei}"
XMLID = "{http://www.w3.org/XML/1998/namespace}id"
DUR = {"breve": "breve", "1": "w", "2": "h", "4": "q", "8": "e", "16": "s", "32": "32nd", "64": "64th"}
SHARPS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLATS = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]

_tk = None


def _toolkit():
    global _tk
    if _tk is None:
        verovio.enableLog(verovio.LOG_OFF)
        _tk = verovio.toolkit()
        _tk.setInputFrom("pae")
    return _tk


def name(midi, flats=False):
    """Sharps in sharp and natural keys, flats in flat keys (enharmonic spelling is a guess)."""
    return f"{(FLATS if flats else SHARPS)[midi % 12]}{midi // 12 - 1}"


def _dur(el, inherit=None):
    d = el.get("dur") or inherit or "?"
    return DUR.get(d, d) + "." * int(el.get("dots") or 0)


def readable(clef, keysig, timesig, data):
    """'| C4 q  C4 h ... |' for one incipit. Pitches are sounding pitches (key signature and
    accidentals applied); chords are [A4 C5]; (g) marks a grace note; ~ a tie into the next note;
    (3:2) marks a note inside a tuplet (three in the time of two)."""
    tk = _toolkit()
    tk.loadData(json.dumps({"clef": clef, "keysig": keysig, "timesig": timesig, "data": expand_repeats(data)}))
    tk.renderToMIDI()
    root = ET.fromstring(tk.getMEI())
    flats = (keysig or "").startswith("b")
    parent = {child: p for p in root.iter() for child in p}

    def in_grace_group(el):
        while el is not None:
            if el.tag == MEI + "graceGrp":
                return True
            el = parent.get(el)
        return False

    def tuplet(el):
        while el is not None:
            if el.tag == MEI + "tuplet":
                return f"({el.get('num') or '3'}:{el.get('numbase') or '2'})"
            el = parent.get(el)
        return ""
    tied = {t.get("startid", "").lstrip("#") for t in root.iter(MEI + "tie")}
    bars = []
    for m in root.iter(MEI + "measure"):
        toks = []
        for layer in m.iter(MEI + "layer"):
            for el in layer.iter():
                tag = el.tag.replace(MEI, "")
                if tag == "note" and el.get("_inchord") is None:
                    pitch = tk.getMIDIValuesForElement(el.get(XMLID)).get("pitch")
                    tok = (name(pitch, flats) if pitch else "?") + " " + _dur(el) + tuplet(el)
                    if el.get("grace") or in_grace_group(el):
                        tok += "(g)"
                    if el.get(XMLID) in tied:
                        tok += "~"
                    toks.append(tok)
                elif tag == "chord":
                    notes = el.findall(MEI + "note")
                    for n in notes:
                        n.set("_inchord", "1")
                    ps = [tk.getMIDIValuesForElement(n.get(XMLID)).get("pitch") for n in notes]
                    toks.append("[" + " ".join(name(p, flats) for p in ps if p) + "] " + _dur(el) + tuplet(el))
                elif tag == "rest":
                    toks.append("rest " + _dur(el) + tuplet(el))
                elif tag in ("mRest", "multiRest"):
                    toks.append("rest" + (f" x{el.get('num')} bars" if el.get("num") else ""))
        bars.append("  ".join(toks) or "rest")
    return "| " + " | ".join(bars) + " |"


BEATS = {"long": 16.0, "breve": 8.0, "1": 4.0, "2": 2.0, "4": 1.0, "8": 0.5, "16": 0.25, "32": 0.125, "64": 0.0625,
         "128": 0.03125}
# Mensural values (minima, semibrevis ...) are left out on purpose: their ratios depend on the
# mensuration, so they are read as unknown and never agree in rhythm.


def _bar_beats(timesig):
    """Quarter-note beats in one bar, for whole-bar rests; 4 when the signature is not a fraction."""
    m = re.match(r"\s*(\d+)/(\d+)", timesig or "")
    return int(m.group(1)) * 4 / int(m.group(2)) if m else 3.0 if (timesig or "").strip() == "3" else 4.0


def _meter_change(el):
    """Beats per bar if this MEI element sets a metre (a mid-incipit change such as @3/4), else None."""
    count = el.get("meter.count") or (el.get("count") if el.tag == MEI + "meterSig" else None)
    unit = el.get("meter.unit") or (el.get("unit") if el.tag == MEI + "meterSig" else None)
    if count and unit:
        try:
            return float(count) * 4 / float(unit)
        except ValueError:
            return None
    sym = el.get("meter.sym") or (el.get("sym") if el.tag == MEI + "meterSig" else None)
    return 4.0 if sym in ("common", "cut") else None


def events(clef, keysig, timesig, data):
    """Sounding notes as [(MIDI pitch, beats until the next note)], for rhythm-aware comparison:
    grace notes dropped, a tied note merged with its continuation, a chord read by its first note,
    a rest (whole bars included) added to the note before it, leading rests dropped; tuplets scaled
    (3 in the time of 2). A duration Verovio gives that is not in BEATS (mensural values) comes
    out as None, and stays None when a rest follows; rhythm comparison treats it as a mismatch."""
    tk = _toolkit()
    tk.loadData(json.dumps({"clef": clef, "keysig": keysig, "timesig": timesig, "data": expand_repeats(data)}))
    tk.renderToMIDI()
    root = ET.fromstring(tk.getMEI())
    parent = {child: p for p in root.iter() for child in p}

    def scale(el):
        f = 1.0
        while el is not None:
            if el.tag == MEI + "tuplet":
                f *= float(el.get("numbase") or 2) / float(el.get("num") or 3)
            el = parent.get(el)
        return f

    def grace(el):
        while el is not None:
            if el.get("grace") or el.tag == MEI + "graceGrp":
                return True
            el = parent.get(el)
        return False

    def beats(el):
        b = BEATS.get(el.get("dur") or "")
        if b is None:
            return None
        d = int(el.get("dots") or 0)
        return b * (2 - 0.5 ** d) * scale(el)

    def add(prev, b):
        return None if prev is None or b is None else prev + b

    tied = {t.get("startid", "").lstrip("#") for t in root.iter(MEI + "tie")}
    out, tie_open = [], False
    bar = _bar_beats(timesig)
    for el in root.iter():
        tag = el.tag.replace(MEI, "")
        change = _meter_change(el)
        if change:
            bar = change
        if tag == "chord":
            first = el.find(MEI + "note")
            for n in el.findall(MEI + "note"):
                n.set("_inchord", "1")
            if first is None or grace(el):
                continue
            pitch = tk.getMIDIValuesForElement(first.get(XMLID)).get("pitch")
            if tie_open and out:
                out[-1][1] = add(out[-1][1], beats(el))
            else:
                out.append([pitch, beats(el)])
            tie_open = first.get(XMLID) in tied
        elif tag == "note" and el.get("_inchord") is None:
            if grace(el):
                continue
            pitch = tk.getMIDIValuesForElement(el.get(XMLID)).get("pitch")
            if tie_open and out:
                out[-1][1] = add(out[-1][1], beats(el))
            else:
                out.append([pitch, beats(el)])
            tie_open = el.get(XMLID) in tied
        elif tag == "rest" and out:
            out[-1][1] = add(out[-1][1], beats(el))
            tie_open = False
        elif tag in ("mRest", "multiRest") and out:
            out[-1][1] = add(out[-1][1], bar * int(el.get("num") or 1))
            tie_open = False
    return [(p, b) for p, b in out if p]


EVENTS_VERSION = 3  # part of the cache key: raise it whenever events() changes


def _serve():
    """Worker loop for events_many(): one JSON incipit per line in, one JSON event list per line out."""
    import sys
    for line in sys.stdin:
        i = json.loads(line)
        try:
            ev = events(i["clef"], i["keysig"], i["timesig"], i["data"])
        except Exception:
            ev = []
        sys.stdout.write(json.dumps(ev) + "\n")
        sys.stdout.flush()


def events_many(items, cache_path):
    """events() for many incipits ({clef, keysig, timesig, data}), in a worker process so that an
    incipit that crashes Verovio (it segfaults on some malformed input) costs only that incipit:
    the worker is restarted after it and the incipit gets no events. Results are cached on disk by
    the incipit's content. Returns a list parallel to items."""
    import hashlib
    import os
    import subprocess
    import sys
    key = lambda i: hashlib.sha1(json.dumps([EVENTS_VERSION, i["clef"], i["keysig"], i["timesig"], i["data"]]).encode()).hexdigest()
    cache = {}
    if os.path.exists(cache_path):
        with open(cache_path) as f:
            for line in f:
                k, ev = json.loads(line)
                cache[k] = ev
    keys = [key(i) for i in items]
    todo = []
    seen = set()
    for k, i in zip(keys, items):
        if k not in cache and k not in seen:
            seen.add(k)
            todo.append((k, i))
    os.makedirs(os.path.dirname(cache_path), exist_ok=True)
    with open(cache_path, "a") as out:
        pos = 0
        while pos < len(todo):
            proc = subprocess.Popen([sys.executable, os.path.abspath(__file__), "--serve"], stdin=subprocess.PIPE,
                                    stdout=subprocess.PIPE, text=True, bufsize=1)
            while pos < len(todo):
                k, i = todo[pos]
                try:
                    proc.stdin.write(json.dumps(i) + "\n")
                    proc.stdin.flush()
                    line = proc.stdout.readline()
                except BrokenPipeError:
                    line = ""
                if not line:  # the worker crashed on this incipit
                    ev = []
                    pos += 1
                    cache[k] = ev
                    out.write(json.dumps([k, ev]) + "\n")
                    break
                ev = json.loads(line)
                cache[k] = ev
                out.write(json.dumps([k, ev]) + "\n")
                pos += 1
            proc.kill()
            proc.wait()
    return [cache[k] for k in keys]


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--serve"]:
        _serve()
