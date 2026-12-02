"""Search RISM's monthly export locally for attributed copies of the anonymous sources' music.

    uv run python tools/local_search.py              # writes runs/<slug>/local.json for every genre
    uv run python tools/local_search.py --all <out>  # every anonymous source, for calibration

RISM's own incipit search (tools/discover.py) compares only the first three bars of each movement,
in the same key and metre, and drops an opening with more than 40 hits. This search runs over the
export parsed by tools/rism_export.py, for the sources with no lead from the other conditions:
- it retrieves by staff positions (pae.staff_positions: letter steps, accidentals ignored), so a copy
  in another key or metre is found, through windows of WINDOW + 1 notes at the opening, allowing
  either incipit to start up to START - 1 notes later (a pickup, or a part entering after rests);
  windows that are only a scale run or broken-chord figuration are skipped;
- a pair is kept only if the incipits agree for MIN_NOTES notes (or 8 covering most of the shorter
  one), from at or near both starts, in pitch intervals with the key signatures applied
  (pae.anchored), and in rhythm too for RHYTHM_NOTES notes (notation.events: pitch step and
  duration ratio, so halved note values agree);
- the candidates are merged with RISM's own results for the source and judged by leads.py's quick
  rule and full comparison;
- a lead is kept only when that names a single composer and the best local copy agrees for
  LEAD_NOTES notes or more. Calibrated on the sources with reviewed verdicts, using the local
  candidates alone: 102 of 109 such leads named the confirmed composer, against 178 of 240 with no cut
  (research/local-search-2026-12-01.md).

runs/<slug>/local.json records the export it ran on and, for each source with a lead, the leads kept and
its local candidates (RISM ids, the anonymous incipits matched, notes agreeing); tools/leads.py reads
the leads.
"""
import collections
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genres  # noqa: E402
import notation  # noqa: E402
import pae  # noqa: E402
import rism  # noqa: E402
import rism_export  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WINDOW = 7          # intervals, i.e. 8 notes with repeats collapsed, as in leads.matches()
LEAD_NOTES = 12     # agreement a lead's best local copy needs (see the docstring)
START = 3           # "opening" = the first START positions (a pickup or a note before the figure)
NOT_COMPOSERS = ("", "Anonymus", "Compilations")


def _windows(data, graces=False):
    """(position, window) for every window of WINDOW staff-position intervals that is not a plain
    scale run or broken-chord figuration."""
    try:
        seq = pae.dedup(pae.staff_positions(data, graces=graces))
    except Exception:
        return []
    iv = pae.intervals(seq)
    out = []
    for i in range(len(iv) - WINDOW + 1):
        w = tuple(iv[i:i + WINDOW])
        if len({abs(x) for x in w}) == 1:
            continue  # a scale run, or one leap size throughout (alternating thirds, repeated octaves)
        if all(w[k] == w[k + 2] for k in range(WINDOW - 2)):
            continue  # a two-interval pattern repeated (Alberti-like figures)
        if pae.figuration(seq, i, WINDOW + 1) > 0.5:
            continue
        out.append((i, w))
    return out


def _sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def export_signature():
    """The export downloaded and the parsed file actually searched (they differ after an interrupted
    re-parse)."""
    return {"file": "source-latest.xml.gz", "sha1": _sha1(rism_export.XML), "size": os.stat(rism_export.XML).st_size,
            "parsed_sha1": _sha1(rism_export.JSONL)}


def anonymous_sources(slug):
    with open(os.path.join(ROOT, "runs", slug, "results.json")) as f:
        results = json.load(f)
    return [r for r in results if rism.creator(rism.source(r["id"])) == "Anonymus"]


MIN_NOTES = 10       # agreement needed, in notes with repeats collapsed ...
SHORT = (8, 0.8)     # ... or 8 notes covering 80% of the shorter incipit, as in leads.matches()


def _pitch_seq(data, ks, graces=False):
    try:
        return pae.dedup(pae.pitches(data, ks, graces=graces))
    except Exception:
        return []


def _agreement(a, b):
    """Notes agreeing in pitch intervals, with one sequence matched from its own start against the
    other's start or a point up to START - 1 notes into it (a pickup, or a part entering a note or
    two later); 0 if it does not reach the bar above. Like pae.anchored, but only near the starts, so
    a longer agreement later in an incipit cannot hide one at the opening."""
    a, b = pae.dedup(a), pae.dedup(b)
    ia, ib = pae.intervals(a), pae.intervals(b)
    best = 0
    for i, j in [(0, 0)] + [(k, 0) for k in range(1, START)] + [(0, k) for k in range(1, START)]:
        best = max(best, pae.lcp(ia[i:], ib[j:]))
    n = best + 1 if best else 0
    if n >= MIN_NOTES or (n >= SHORT[0] and n >= SHORT[1] * min(len(a), len(b))):
        return n
    return 0


RHYTHM_NOTES = 8     # notes agreeing in pitch step and duration ratio, from at or near both starts


def _events(inc_like):
    try:
        return notation.events(inc_like["clef"], inc_like["keysig"], inc_like["timesig"], inc_like["data"])
    except Exception:
        return []


def _tokens(ev):
    """(pitch step, duration ratio) for each note after the first; the ratio of the last note is
    dropped, since an incipit often stops mid-note."""
    out = []
    for k in range(1, len(ev)):
        if k == len(ev) - 1:
            ratio = None
        elif ev[k][1] and ev[k - 1][1]:
            ratio = round(ev[k - 1][1] / ev[k][1], 3)
        else:
            ratio = float("nan")  # a duration the decoder could not read: never agrees
        out.append((ev[k][0] - ev[k - 1][0], ratio))
    return out


def rhythm_agreement(a, b):
    """Notes agreeing in pitch step and rhythm (duration ratios, so halved note values still agree),
    one incipit starting at its first note and the other within its first START notes."""
    ta, tb = _tokens(a), _tokens(b)
    best = 0
    for i, j in [(0, 0)] + [(k, 0) for k in range(1, START)] + [(0, k) for k in range(1, START)]:
        n = 0
        while i + n < len(ta) and j + n < len(tb):
            x, y = ta[i + n], tb[j + n]
            if x[0] != y[0] or (x[1] is not None and y[1] is not None and x[1] != y[1]):
                break
            n += 1
        best = max(best, n + 1 if n else 0)
    return best


EVENTS_CACHE = os.path.join(ROOT, ".cache", "rism-export", "events.jsonl")
EXPORT_INCIPITS = {}  # RISM id -> incipits from the export, for the candidates the search found


def decide(r, local):
    """Apply leads.py's quick rule and full comparison to RISM's own candidates for this source plus
    the local ones. Composers are grouped without their dates (the export gives none). Returns
    [{"composer", "matched", "sources"}]."""
    import leads as L
    undated = lambda c: c.split(" (")[0].strip()
    cands = {c["id"]: {**c, "composer": undated(c["composer"])} for c in r["candidates"]}
    for sid, h in local.items():
        if sid in cands:
            cands[sid]["movements"] = sorted(set(cands[sid]["movements"]) | set(h["incipits"]))
        else:
            cands[sid] = {"id": sid, "composer": undated(h["composer"]), "movements": h["incipits"]}
    union = {**r, "candidates": sorted(cands.values(), key=lambda c: c["id"])}
    found = L.build_leads([union]) or L.full_comparison_leads([union], set())[0]
    return [{"composer": e["composer"], "matched": e["matched"], "sources": e["sources"]} for e in found]


def _agrees_in_rhythm(ours, theirs):
    rn = rhythm_agreement(ours, theirs)
    return rn >= RHYTHM_NOTES or (rn >= 6 and rn >= 0.8 * min(len(ours), len(theirs)))


def _export_windows(data):
    """Opening windows of an attributed incipit, read with grace notes dropped and kept."""
    return {w for graces in (False, True) for i, w in _windows(data, graces) if i < START}


SCAN_CACHE = os.path.join(ROOT, ".cache", "rism-export", "scans")


def _scan_key(target_ids):
    """Everything stage 1's result depends on: the parsed export, the targets, the constants and the
    code of the functions it runs (and all of pae.py). Any change gives a new key, so a stale scan is
    never reused; changing only the rhythm check or the lead cut reuses it."""
    import inspect
    h = hashlib.sha1()
    h.update(_sha1(rism_export.JSONL).encode())
    h.update(json.dumps(sorted(target_ids)).encode())
    h.update(json.dumps([WINDOW, START, MIN_NOTES, SHORT, NOT_COMPOSERS]).encode())
    for f in (_windows, _export_windows, _pitch_seq, _agreement, _scan):
        h.update(inspect.getsource(f).encode())
    with open(pae.__file__, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def _scan(targets, seqs, start):
    """Stage 1, one pass over the export (about a minute), cached in SCAN_CACHE under _scan_key.
    Returns [(anon, label, rism id, incipit no, composer, pitch notes, incipit)] and the matched
    copies' incipits."""
    target_ids = {r["id"] for r in targets}
    path = os.path.join(SCAN_CACHE, _scan_key(target_ids) + ".json")
    if os.path.exists(path):
        with open(path) as f:
            cached = json.load(f)
        return [tuple(p) for p in cached["pairs"]], cached["incipits"]
    pairs, incipits = {}, {}
    for s in rism_export.sources():
        if s["c"] in NOT_COMPOSERS or s["id"].split("/")[-1] in target_ids:
            continue
        sid = rism.rid(s["id"])
        matched_any = False
        for inc in s["i"]:
            found = set()
            for w in _export_windows(inc["p"]):
                found |= start.get(w, set())
            if not found:
                continue
            theirs = [_pitch_seq(inc["p"], inc["k"], g) for g in (False, True)]  # graces dropped and kept, as for ours
            for anon, label, graces in found:
                n = max(_agreement(seqs[(anon, label, graces)], t) for t in theirs)
                if n:
                    matched_any = True
                    k = (anon, label, sid, inc["n"])
                    if k not in pairs or n > pairs[k][1]:
                        pairs[k] = (s["c"], n, {"clef": inc["g"], "keysig": inc["k"], "timesig": inc["t"], "data": inc["p"]})
        if matched_any:
            incipits[sid] = [{"inc": i["n"], "clef": i["g"], "keysig": i["k"], "timesig": i["t"], "data": i["p"],
                              "voice": i.get("m", ""), "text": ""} for i in s["i"]]
    out = [k + v for k, v in pairs.items()]
    os.makedirs(SCAN_CACHE, exist_ok=True)
    with open(path + ".part", "w") as f:
        json.dump({"pairs": out, "incipits": incipits}, f)
    os.replace(path + ".part", path)
    return out, incipits


def search(targets):
    """{anon id: {rism id: {"composer", "incipits", "notes"}}} for the target sources.

    Stage 1 (_scan, one cached pass over the export): windows of WINDOW + 1 staff positions retrieve
    pairs, kept if the incipits agree in pitch intervals from at or near both starts. Stage 2: those
    pairs are decoded with rhythm (notation.events_many, cached, crash-isolated) and kept if they
    agree in rhythm too."""
    start = collections.defaultdict(set)
    seqs, anon_items = {}, {}
    for r in targets:
        for inc in rism.incipits(rism.source(r["id"])):
            anon_items[(r["id"], inc["inc"])] = {k: inc[k] for k in ("clef", "keysig", "timesig", "data")}
            for graces in (False, True):
                seqs[(r["id"], inc["inc"], graces)] = _pitch_seq(inc["data"], inc["keysig"], graces)
                for i, w in _windows(inc["data"], graces):
                    if i < START:
                        start[w].add((r["id"], inc["inc"], graces))
    pairs, incipits = _scan(targets, seqs, start)
    EXPORT_INCIPITS.update(incipits)
    anon_keys = sorted(anon_items)
    decoded = notation.events_many([anon_items[k] for k in anon_keys] + [p[6] for p in pairs], EVENTS_CACHE)
    anon_ev = dict(zip(anon_keys, decoded[:len(anon_keys)]))
    hits = collections.defaultdict(dict)
    for (anon, label, sid, _, composer, n, _), theirs in zip(pairs, decoded[len(anon_keys):]):
        if not _agrees_in_rhythm(anon_ev[(anon, label)], theirs):
            continue
        h = hits[anon].setdefault(sid, {"composer": composer, "incipits": set(), "notes": 0})
        h["incipits"].add(label)
        h["notes"] = max(h["notes"], n)
    return {anon: {sid: {**h, "incipits": sorted(h["incipits"])} for sid, h in cands.items()}
            for anon, cands in hits.items()}


def keep(found_leads, local):
    """The leads kept: one composer only, with a local copy agreeing for LEAD_NOTES notes or more.
    decide() groups composers by name without dates, so the lead's copies are checked against RISM's
    person ids: two people of one name (two Vinzenz Mascheks, or two 'Wagner, Carl (19.sc)') are two
    composers, and no lead."""
    if len(found_leads) != 1:
        return []
    notes = [local[sid]["notes"] for sid in found_leads[0]["sources"] if sid in local]
    if not notes or max(notes) < LEAD_NOTES:
        return []
    if len({rism.creator_id(rism.source(sid)) or rism.creator(rism.source(sid)) for sid in found_leads[0]["sources"]}) > 1:
        return []
    return found_leads


GENRES = tuple(genres.searched_slugs())


def main(everything=None):
    """One pass over the export for all genres. A source searched in two genres is searched once,
    under each genre's file it belongs to."""
    by_genre = {g: anonymous_sources(g) for g in GENRES}
    if everything:
        targets = {r["id"]: r for g in GENRES for r in by_genre[g]}
        found = search(list(targets.values()))
        with open(everything, "w") as f:
            json.dump(found, f, ensure_ascii=False, indent=0)
        print(len(targets), "sources;", len(found), "with local candidates")
        return
    # Targets: sources with no lead from RISM's search or LaRue. Sources already matched through this
    # search stay in, so a rerun keeps their leads.
    targets_by_genre = {}
    for g in GENRES:
        with open(os.path.join(ROOT, "runs", g, "leads.json")) as f:
            led = {e["anon"] for e in json.load(f) if e.get("rule") != "local search"}
        targets_by_genre[g] = [r for r in by_genre[g] if r["id"] not in led]
    targets = {r["id"]: r for g in GENRES for r in targets_by_genre[g]}
    signature = export_signature()  # before the search, so a re-parse during it cannot relabel the results
    found = search(list(targets.values()))
    import leads as L
    L.candidate_incipits = lambda cid: EXPORT_INCIPITS.get(cid) or rism.incipits(rism.source(cid))
    for g in GENRES:
        rows, counts = [], collections.Counter()
        for r in targets_by_genre[g]:
            if not found.get(r["id"]):
                continue
            counts["with local candidates"] += 1
            counts["candidate copies"] += len(found[r["id"]])
            kept = keep(decide(r, found[r["id"]]), found[r["id"]])
            if kept:  # only sources with a lead are recorded; the rest are found again on a rerun
                rows.append({"anon": r["id"], "leads": kept,
                             "candidates": sorted(({"id": sid, "composer": h["composer"], "movements": h["incipits"], "notes": h["notes"]}
                                                   for sid, h in found[r["id"]].items()), key=lambda c: c["id"])})
        with open(os.path.join(ROOT, "runs", g, "local.json"), "w") as f:
            json.dump({"export": signature, "window": WINDOW, "lead_notes": LEAD_NOTES, "sources": rows}, f,
                      ensure_ascii=False, indent=1)
        print(g, len(by_genre[g]), "anonymous sources;", len(targets_by_genre[g]), "without a lead;",
              counts["with local candidates"], "with local candidates;", counts["candidate copies"], "candidate copies;",
              len(rows), "sources with a lead;", sum(len(r["leads"]) for r in rows), "leads")


if __name__ == "__main__":
    main(sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--all" else None)
