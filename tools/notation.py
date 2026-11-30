"""Plaine & Easie incipits to a readable note list with pitch and rhythm, via Verovio.

pae.py keeps only pitch. A reviewer comparing two openings also needs durations, ties, rests
and grace notes, so this renders each incipit through Verovio (the same engine the site uses)
and lists the sounding notes bar by bar, e.g. "| C4 q  C4 h  C4 q~ | C4 h ...".
"""
import json
import re
import xml.etree.ElementTree as ET

import verovio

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


OCTAVE = re.compile(r"('+|,+)")
DURATION = re.compile(r"(?<![xbn])([0-9]\.*)(?=[{(]*[',A-G\-qg^]|[{(]*[0-9]?[A-G])")


def expand_repeats(data):
    """Write out `i` (repeat the previous bar). Verovio replays the bar with the octave and
    duration in force at the end of the previous bar, not at its start; prefix both."""
    bars = data.split("/")
    out = []
    for k, bar in enumerate(bars):
        if bar.strip() == "i" and out:
            prev = out[-1]
            before = "/".join(out[:-1])
            octs = OCTAVE.findall(before)
            durs = DURATION.findall(before)
            prefix = ""
            if not re.match(r"\s*[{(]*('+|,+)", prev) and octs:
                prefix += octs[-1]
            if not re.match(r"\s*[{(]*[0-9]", prev) and durs:
                prefix = durs[-1] + prefix
            out.append(prefix + prev)
        else:
            out.append(bar)
    return "/".join(out)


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
