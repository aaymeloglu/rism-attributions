"""Checks that keep verdicts, lead evidence, exported data and the built site consistent.

The consistency tests between data/verdicts.csv and the automatic catalogue flags in
runs/*/leads.json exist because each failure mode below reached the published site once:
a copy already cited in another RISM record counted as new, a disputed or surname-only
attribution counted as secure, and a match with a different movement described as a whole work.
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import verdict  # noqa: E402  (the vocabularies live in tools/verdict.py)

VERDICTS, ATTRIBUTION, PRIOR = set(verdict.VERDICTS), set(verdict.ATTRIBUTION), set(verdict.PRIOR)
SHOWN = {"confirmed", "probable", "unresolved"}
# Archived blind-reading rounds (packets, key, answers, scored.json); every blind row traces to one.
_ROUND2 = ROOT / "research" / "verification-2026-11-29" / "round2"
BLIND_ROUNDS = [_ROUND2 / sub for sub in ("blind", "movement-search", "reissue-blind", "reissue-movement-search")] + [
    ROOT / "research" / "rivals-2026-12-01" / "blind", ROOT / "research" / "full-comparison-2026-12-01" / "blind",
    ROOT / "research" / "full-comparison-2026-12-01" / "blind2", ROOT / "research" / "larue-2026-12-01" / "blind",
    ROOT / "research" / "larue-2026-12-01" / "blind2", ROOT / "research" / "local-search-2026-12-01" / "blind", ROOT / "research" / "local-search-2026-12-01" / "blind2", ROOT / "research" / "local-search-2026-12-01" / "blind3"]


def verdict_rows():
    with open(ROOT / "data" / "verdicts.csv") as f:
        return list(csv.DictReader(f))


def leads():
    out = {}
    for p in sorted((ROOT / "runs").glob("*/leads.json")):
        for e in json.loads(p.read_text()):
            out[(e["anon"], e["composer"])] = e
    return out


def kept():
    """(verdict row, lead) for every lead not rejected."""
    L = leads()
    return [(r, L[(r["anon_id"], r["composer"])]) for r in verdict_rows() if r["verdict"] != "rejected"]


def test_vocabulary():
    rows = verdict_rows()
    keys = [(r["anon_id"], r["composer"]) for r in rows]
    assert len(keys) == len(set(keys)), "duplicate verdict rows"
    for r in rows:
        assert r["verdict"] in VERDICTS, r
        assert re.fullmatch(r"\d+", r["anon_id"]), r
        assert r["note"], (r["anon_id"], r["composer"], "every verdict needs a note")
        if r["verdict"] == "rejected":
            assert r["attribution"] == r["prior"] == "", r
        else:
            assert r["attribution"] in ATTRIBUTION and r["prior"] in PRIOR, r


def test_every_lead_has_exactly_one_verdict():
    L, rows = set(leads()), {(r["anon_id"], r["composer"]) for r in verdict_rows()}
    assert L == rows, {"leads without verdict": sorted(L - rows)[:5], "verdicts without lead": sorted(rows - L)[:5]}


def test_prior_documentation_is_not_called_new():
    for r, e in kept():
        if e["prior_documentation"]:
            assert r["prior"] == "comparator-record", (r["anon_id"], "an attributed copy's record already cites this copy")
        if e["catalogue_number_in_title"]:
            assert r["prior"] != "new", (r["anon_id"], "the anonymous record already carries the catalogue number")
        if e["names_composer"] and r["prior"] == "new":
            reason = prior_resolutions().get((r["anon_id"], r["composer"]), "")
            assert len(reason) >= 40, (r["anon_id"], "the anonymous record mentions the composer; call it anonymous-record or say in "
                                       "data/prior_resolutions.csv why the mention does not document this match")


def test_title_naming_the_work_is_not_new_without_reason():
    """If the anonymous title already names the matched work, the find is new only when the title
    is a libretto several composers set, and the note must say whose setting it is."""
    for r, e in kept():
        if e.get("title_names_work") and r["prior"] == "new":
            assert re.search(r"setting", r["note"], re.I), (r["anon_id"], "title already names the work; say why the match adds a composer")


def _surname(name):
    return name.split(",")[0].split(" (")[0].strip()


def prior_resolutions():
    with open(ROOT / "data" / "prior_resolutions.csv") as f:
        return {(r["anon_id"], r["composer"]): r["reason"] for r in csv.DictReader(f)}


def resolutions():
    with open(ROOT / "data" / "attribution_resolutions.csv") as f:
        return {(r["anon_id"], r["composer"], r["flag"]): r["reason"] for r in csv.DictReader(f)}


def test_attribution_flags_are_resolved_or_reflected():
    """'secure' means one unqualified composer. A qualified attribution (conjectural, alleged,
    doubtful) is never secure; a bare surname is name-only or disputed; every other flag, on the
    attributed copies or in the anonymous record's own authorship notes, needs a written
    resolution in data/attribution_resolutions.csv. Mentioning a flag is not resolving it."""
    res = resolutions()
    for r, e in kept():
        flags = e["attribution_flags"] + [f for f in e.get("anonymous_record_authorship", []) if "(Misattributed)" not in f]
        for flag in flags:
            if "names no identifiable person" in flag:
                assert r["attribution"] in ("name-only", "disputed", "work-only"), (r["anon_id"], flag)
            elif "qualified as" in flag:
                assert r["attribution"] != "secure", (r["anon_id"], flag, "a qualified attribution is not secure")
            elif r["attribution"] == "secure":
                reason = res.get((r["anon_id"], r["composer"], flag), "")
                assert len(reason) >= 40, (r["anon_id"], flag, "resolve in data/attribution_resolutions.csv or change the attribution")

def test_internal_matches_cite_the_incipit():
    """When the anonymous incipit matches an attributed incipit with a different RISM number
    (anonymous 1.1.1 against 1.2.1), the note must cite that incipit by RISM's own identifier and
    describe it from the record, since RISM numbering mixes movements, sections, parts and pieces."""
    for r, e in kept():
        if r["verdict"] not in ("confirmed", "probable"):
            continue
        for im in e["internal_matches"]:
            ident = im.split(" -> ")[1].split(" ")[1]
            assert ident in r["note"], (r["anon_id"], im, "cite the attributed copy's incipit identifier")


def test_no_computed_movement_numbers():
    """Movement numbers computed from incipit positions have been wrong; notes use RISM's labels."""
    for r in verdict_rows():
        assert not re.search(r"\bmovements? [IVXL]+\b", r["note"]), (r["anon_id"], r["note"][:80])

def test_vocal_matches_are_described():
    """A match with an incipit labelled Recitativo, Aria, Kyrie... is not an overture or a symphony
    movement by default; the note must say what vocal number it is."""
    import context
    for r, e in kept():
        for vm in e["vocal_matches"]:
            word = context.vocal_label(vm)
            assert word.lower()[:6] in r["note"].lower(), (r["anon_id"], vm, "say which vocal number matched")


def test_text_mismatch_is_described():
    """The same melody under different words is a contrafactum or a coincidence; the note must say so."""
    for r, e in kept():
        if e.get("text_mismatch") and r["verdict"] in ("confirmed", "probable"):
            assert re.search(r"\btext|\bwords|contrafact", r["note"], re.I), (r["anon_id"], e["text_mismatch"], "say the words differ")


def test_transposition_claims_match_the_evidence():
    for r, e in kept():
        claims = re.search(r"\btranspos", r["note"], re.I)
        if claims and not re.search(r"\bnot\b[^.;]*transpos|transpos[^.;]*\bnot\b|no transposition", r["note"], re.I):
            assert e["transposed"], (r["anon_id"], "note says transposed, but every matching incipit is in the same key")


def test_key_label_mismatch_is_noted():
    for r, e in kept():
        if e["key_label_mismatch"]:
            assert re.search(r"titl|label|key", r["note"], re.I), (r["anon_id"], "RISM's title key disagrees with the encoded key signature")


def test_attributions_match_verdicts():
    rows = {(r["anon_id"], r["composer"]): r for r in verdict_rows()}
    data = json.loads((ROOT / "data" / "attributions.json").read_text())
    seen = set()
    order = ["confirmed", "probable", "unresolved", "rejected"]
    for rec in data:
        for lead in rec["leads"]:
            key = (rec["id"], lead["composer"])
            seen.add(key)
            for f in ("verdict", "attribution", "prior", "note"):
                assert lead[f] == rows[key][f], (key, f, "re-run tools/export.py")
            if lead["verdict"] == "confirmed":
                assert any(p["counts"] for p in lead["incipits"]), (key, "confirmed needs at least one agreeing incipit")
            if lead["attribution"] == "secure":
                assert not any("qualified as" in f for f in lead["attribution_flags"]), key
        assert rec["verdict"] == min((x["verdict"] for x in rec["leads"]), key=order.index)
    assert seen == set(rows), "attributions.json is stale; re-run tools/export.py"


def test_concordances_are_reviewed():
    """Every automatic candidate needs a verdict, so a rejected pair cannot reappear on regeneration."""
    for c in json.loads((ROOT / "data" / "anonymous_concordances.json").read_text()):
        assert c["verdict"] in ("same", "probable", "rejected"), (c["a"], c["b"], "add to data/concordance_verdicts.csv")
        assert len({m["a"].split(" ")[0].rsplit(".", 1)[0] for m in c["incipits"]}) >= 2, c
        assert all(m["pitches"] >= 8 for m in c["incipits"]), c


def test_pae_parser():
    from pae import anchored, pitches, sim
    a = pitches("''8GGAGE/4C8CC4D8DD/4E8CGGAGE", "n")
    b = pitches("8''G{GAGE}/4C8{CC}4D8{DD}/4E8{CG}{GAGE}/", "n")
    assert a[:5] == [79, 79, 81, 79, 76]
    assert sim(a, b) == 12, "grouping braces must not change pitches"
    assert sim(pitches("''8GGAGE", "n"), pitches("''8AABAxF", "n")) == 4, "comparison is by interval"
    assert pitches("'4B", "bBE") == [70] and pitches("'4nB", "bBE") == [71]
    assert len(pitches("'4ABAG/i/i/", "n")) == len(pitches("'4ABAG/ABAG/ABAG/", "n")) == 12, "measure repeat"
    assert pitches("!{6'B''B}!ff/", "bBE") == [70, 82] * 3, "repeated group: once plus one per f"
    assert pitches("'4Dqq6{EDC}r8E", "xFC") == [62, 64] and pitches("'4Dqq6{EDC}r8E", "xFC", graces=True) == [62, 64, 62, 61, 64]
    assert pitches("'4xFF/F", "n") == [66, 66, 65], "an accidental holds to the end of the measure"
    assert pitches("'4xFF''F", "n") == [66, 66, 77], "only in the same octave"
    assert pitches("'4nBB/B", "bBE") == [71, 71, 70] and pitches("'4xF$bBE F", "n") == [66, 65]
    assert pitches("@3/4 %C-1'4CDE", "n") == [60, 62, 64] and pitches("$bBE'4B", "n") == [70]
    late = pitches("=4/''GF/AG/{6FGFE}{DC'BnA}/4B-/", "bBEA")
    full = pitches("{8.6'B''E8'BB}/B4G8A/B4E8F/{G-E}-/4''GF/AG/{6FGFE}{DC'BnA}/4", "bBEA")
    assert sim(late, full) < 3 and anchored(late, full)[0] >= 12, "a part entering after rests still matches"


def test_best_eligible_witness_wins():
    """A longer agreement that fails the figuration test must not hide a shorter one that passes."""
    from leads import compare, matches
    anon = {"inc": "1.1.1", "voice": "vl 1", "keysig": "n", "timesig": "c", "text": "",
            "data": "''8CECE/CECE/CECE/CECE/DGAB/''C'BAG/FEDC"}
    tremolo = ("1", [{"inc": "1.1.1", "voice": "vl 1", "keysig": "n", "timesig": "c", "text": "",
                      "data": "''8CECE/CECE/CECE/CECE/CECE/CECE/CECE"}])
    melody = ("2", [{"inc": "1.1.1", "voice": "vl 1", "keysig": "n", "timesig": "c", "text": "",
                     "data": "''8E/DGAB/''C'BAG/FEDC/"}])
    best = compare(anon, [tremolo, melody])
    assert best["source"] == "2" and matches(best), best
    assert any(w["source"] == "1" for w in best.get("failed_witnesses", [])), "failing witness stays visible"


def test_verdict_helper_instances_do_not_clobber(tmp_path):
    """Two Verdicts instances saving in turn must keep both sets of edits."""
    import shutil
    from verdict import Verdicts
    path = tmp_path / "v.csv"
    shutil.copy(ROOT / "data" / "verdicts.csv", path)
    cwd = os.getcwd()
    os.chdir(ROOT)
    try:
        a, b = Verdicts("symphonies", str(path)), Verdicts("concertos", str(path))
        ka, kb = next(iter(a.rows)), next(k for k, r in b.rows.items() if r["genre"] == "concertos")
        a.set(ka[0], ka[1], "rejected", "edit A")
        b.set(kb[0], kb[1], "rejected", "edit B")
        a.save()
        b.save()
        with open(path) as f:
            notes = {(r["anon_id"], r["composer"]): r["note"] for r in csv.DictReader(f)}
        assert notes[ka] == "edit A" and notes[kb] == "edit B"
    finally:
        os.chdir(cwd)


def test_identity_corrections_are_explained():
    for r in verdict_rows():
        if r["identity"]:
            assert r["identity"] != r["composer"], r["anon_id"]
            assert re.search(r"heading", r["note"], re.I), (r["anon_id"], "say that RISM's heading is wrong and why")


def test_title_naming_a_work_set_by_several_composers():
    """'title-names-work' means the title names a work with one known composer. If the dataset
    itself matches that title to two composers, the category cannot apply to it. Leads marked
    'shared' (a joint work, e.g. by two brothers) are not competing settings and are left out."""
    import context
    L = leads()
    by_title = {}
    for r, e in kept():
        if e.get("title_names_work") and r["attribution"] != "shared":
            by_title.setdefault(context._core(e["label"].split(";")[0]), set()).add(r["identity"] or r["composer"])
    for r, e in kept():
        if e.get("title_names_work") and r["prior"] == "title-names-work":
            composers = by_title.get(context._core(e["label"].split(";")[0]), set())
            assert len(composers) <= 1, (r["anon_id"], composers, "several composers set this title")


def test_documented_concordances_say_so():
    for c in json.loads((ROOT / "data" / "anonymous_concordances.json").read_text()):
        if c.get("already_documented") and c["verdict"] != "rejected":
            assert re.search(r"already|cross-referenc", c["note"], re.I), (c["a"], c["b"], "the records already point at each other")

    shown = [c for c in json.loads((ROOT / "data/anonymous_concordances.json").read_text())
             if c["verdict"] in ("same", "probable")]
    count = re.search(r"RISM already documents (\d+) of", (ROOT / "README.md").read_text())
    assert count and int(count[1]) == sum(c["already_documented"] for c in shown), "README concordance total is stale"


def test_local_shelfmark_concordances():
    """Real RISM notes omit D-Dl/PL-Wu when citing copies in the same library."""
    import context
    sources = json.loads((ROOT / "tests/fixtures/local_concordances.json").read_text())
    exported = {(c["a"], c["b"]): c for c in json.loads((ROOT / "data/anonymous_concordances.json").read_text())}
    for a, b in [("212003416", "212003586"), ("212003585", "212003586"),
                 ("212003540", "212003541"), ("300511197", "300511198")]:
        hits = context.prior_documentation(a, sources[a], [(b, sources[b])])
        hits += context.prior_documentation(b, sources[b], [(a, sources[a])])
        assert hits, (a, b, "an explicit local citation was missed")
        assert exported[a, b]["already_documented"], (a, b, "regenerate concordances")
    # A former shelfmark suggests a relationship but does not establish a concordance.
    a, b = "1001012602", "1001012610"
    assert not context.prior_documentation(a, sources[a], [(b, sources[b])])
    assert not context.prior_documentation(b, sources[b], [(a, sources[a])])


def test_shelfmark_references_need_library_and_boundaries():
    import context
    def source(siglum, callno, note=""):
        return {"label": {"en": [f"Concertos; Manuscript copy; {siglum} {callno}"]},
                "notes": {"summary": [{"label": {"en": ["General note"]}, "value": {"none": [note]}}]}}
    anon = source("D-Dl", "Mus.2-O-14")
    assert context.prior_documentation("123456", anon, [("9", source("D-Dl", "Mus.2-O-15", "Partitur unter Mus.2-O-14."))])
    for other in [source("PL-Wu", "Mus.2-O-15", "Partitur unter Mus.2-O-14."),
                  source("D-Dl", "Mus.2-O-14a"),
                  source("D-Dl", "Mus.2-O-15", "Partitur unter D-Dl Mus.2-O-14a."),
                  source("D-Dl", "Mus.2-O-15", "Partitur unter D-Dl Mus.2-O-14,2."),
                  source("D-Dl", "Mus.2-O-15", "See RISM 1234567.")]:
        assert not context.prior_documentation("123456", anon, [("9", other)]), other


def test_shared_paper_is_not_a_concordance():
    """F-Pn 840018321 cites the anonymous Hasse copy D-5433 only for its watermark; that once
    counted as the comparator documenting the music."""
    import context
    def source(siglum, callno, note=""):
        return {"label": {"en": [f"Pieces; Manuscript copy; {siglum} {callno}"]},
                "notes": {"summary": [{"label": {"en": ["General note"]}, "value": {"none": [note]}}]}}
    anon = source("F-Pn", "D-5433")
    paper = source("F-Pn", "D-5434", 'Même papier (filigrane "ICH") que F-Pn D-5395, D-5394 et D-5433')
    assert not context.prior_documentation("123456", anon, [("9", paper)])
    assert context.physical_only('Same watermark as F-Pn D-5433')
    assert not context.physical_only("Konkordanz: F-Pn D-5433, gleicher Kopist")
    assert context.prior_documentation("123456", anon, [("9", source("F-Pn", "D-5434", "Concordance: F-Pn D-5433 (anonyme)"))])


def test_no_local_paths_or_secrets():
    bad = re.compile(r"/Users/|/private/tmp|AIza[0-9A-Za-z_-]{20,}")
    for p in [*ROOT.glob("*.md"), *(ROOT / "tools").glob("*.py"), *(ROOT / "data").glob("*"), *(ROOT / "docs").rglob("*.html")]:
        assert not bad.search(p.read_text()), p


def test_site_is_up_to_date():
    """docs/ must equal a fresh build. Builds into a temp copy so the check is the same locally and in CI."""
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "repo"
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", ".venv", ".cache", "__pycache__"))
        subprocess.run([sys.executable, "docs/_build_site.py"], cwd=dst, check=True)
        for built in (dst / "docs").rglob("*.html"):
            rel = built.relative_to(dst)
            assert (ROOT / rel).read_text() == built.read_text(), f"{rel} is stale; run python3 docs/_build_site.py"
        assert {p.relative_to(dst) for p in (dst / "docs").rglob("*.html")} == {p.relative_to(ROOT) for p in (ROOT / "docs").rglob("*.html")}


def test_reviewed_incipits_point_at_real_pairs():
    """Each row of data/reviewed_incipits.csv must name a lead and one of its anonymous incipits,
    so an override cannot silently go stale."""
    L = leads()
    with open(ROOT / "data" / "reviewed_incipits.csv") as f:
        for r in csv.DictReader(f):
            e = L.get((r["anon_id"], r["composer"]))
            assert e, (r["anon_id"], r["composer"], "no such lead")
            assert any(m["inc"] == r["incipit"] for m in e["incipits"]), (r["anon_id"], r["incipit"])
            assert r["outcome"] in ("same", "different", "unsure"), r


def test_blind_rows_match_the_archived_answers():
    """Every blind row must be a pair a blind reviewer actually called the same, in the archived
    round-2 packets (key + answers), so a row cannot be added by hand under a blind label."""
    confirmed = set()
    for d in BLIND_ROUNDS:
        for x in json.loads((d / "scored.json").read_text()):
            for c in x.get("same", []):
                v = x["candidates"][c]
                if x["kind"] in ("test", "movement") and c != x["expected"]:
                    continue
                confirmed.add((x["anon_id"], x["composer"], x["anon_incipit"], v["source"], v["incipit"]))
    with open(ROOT / "data" / "reviewed_incipits.csv") as f:
        for r in csv.DictReader(f):
            if r["review"].startswith("blind") and r["outcome"] == "same":
                key = (r["anon_id"], r["composer"], r["incipit"], r["source"], r["source_incipit"])
                assert key in confirmed, key


def test_blind_answers_are_complete():
    """Every candidate of every archived item has a verdict, or the scorer lists it as unanswered."""
    for d in BLIND_ROUNDS:
        packets = {it["item"]: it for p in d.glob("batch_*.json") for it in json.loads(p.read_text())}
        for x in json.loads((d / "scored.json").read_text()):
            if x.get("outcome") == "missing":
                continue
            assert set(packets[x["item"]]["candidates"]) <= set(x["reasons"]) | set(x.get("unanswered", [])), (d.name, x["item"])


def test_unqualified_new_matches_were_reread_blind():
    """The main statistic counts unqualified matches not noted in RISM. Each needs at least one
    incipit pair confirmed in a blind re-read, where the reviewer saw no names and chose among decoys."""
    with open(ROOT / "data" / "reviewed_incipits.csv") as f:
        blind = {(r["anon_id"], r["composer"]) for r in csv.DictReader(f) if r["outcome"] == "same" and r["review"].startswith("blind")}
    for r, e in kept():
        if r["verdict"] == "confirmed" and r["attribution"] == "secure" and r["prior"] == "new":
            assert (r["anon_id"], r["composer"]) in blind, (r["anon_id"], r["composer"], "not re-read blind")


def test_literature_rows_point_at_kept_leads():
    kept_keys = {(r["anon_id"], r["composer"]) for r, _ in kept()}
    with open(ROOT / "data" / "literature.csv") as f:
        for r in csv.DictReader(f):
            assert (r["anon_id"], r["composer"]) in kept_keys, r
            assert len(r["citation"]) >= 40, r


def test_verdicts_are_dated():
    """Every verdict carries the ISO day it was reached; the site's Identified column and default
    order come from it."""
    for r in verdict_rows():
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["date"] or ""), f"{r['anon_id']} / {r['composer']}: missing date"
    data = json.loads((ROOT / "data" / "attributions.json").read_text())
    for rec in data:
        assert bool(rec["identified"]) == (rec["verdict"] in ("confirmed", "probable")), rec["id"]


def test_pae_letters():
    """LaRue-style letters: repeats kept, a tie merges only the same letter, chords keep their first
    note, grace notes only on request. Invented examples."""
    import pae
    assert pae.letters("4C+C8DD") == "CDD"
    assert pae.letters("4F+D") == "FD"
    assert pae.letters("4C^E+/D^EF") == "CDF"
    assert pae.letters("8-C{gDC}E") == "CCE"
    assert pae.letters("8-C{gDC}E", graces=True) == "CDCE"
    assert pae.letters("4CD/i/") == "CDCD"


def test_larue_expand_and_keys():
    import larue
    assert larue.expand("3GBD2C") == "GGGBDCC"
    assert larue.expand("2F#GN2A") == "FFGAA"
    assert larue.keys_from_signature("xFC") == {"D", "B-"}
    assert larue.keys_from_signature("bBEA") == {"E$", "C-"}
    assert larue.keys_from_signature("B569") == set()
    assert not larue.same_composer("STAMITZ, Anton (1754-c.1820)", "Stamitz, Johann (1717-1757)")
    assert larue.same_composer("TOESCHI, Cari Joseph", "Toeschi, Carl Joseph (1731-1788)")
    assert larue.same_composer("MARTIN Y SOLER, Vicente (1754-1806)", "Martín y Soler, Vicente (1754-1806)")


def test_larue_pages_are_linked():
    """Every reference to a LaRue line gives its page, and the whole 'line N, p. P' links to that page
    on Manifold."""
    sys.path.insert(0, str(ROOT / "docs"))
    import _build_site
    texts = [r["note"] for r in verdict_rows() if "LaRue" in r["note"]]
    with open(ROOT / "data" / "literature.csv") as f:
        texts += [r["citation"] for r in csv.DictReader(f) if "LaRue" in r["citation"]]
    for t in texts:
        after = t[t.find("LaRue"):]
        assert not re.search(r"\blines? \d+(?:-\d+)?(?:\)|;| and \d)", after), (t[:80], "give the page of every LaRue line")
        out = _build_site.prose(t)
        for ref, page in re.findall(r"(\blines? \d+(?:-\d+)?, p\. (\d+))", after):
            assert f'#page_{page}">{ref}</a>' in out, (t[:80], ref)


def test_staff_positions_and_rhythm():
    """Local search: staff positions ignore accidentals; events merge ties, scale tuplets and drop
    graces; rhythm agreement compares duration ratios, so halved note values still agree. Invented
    examples."""
    import pae
    import notation
    import local_search
    assert pae.staff_positions("'4CDE8F") == pae.staff_positions("'4xCDxEF") == [28, 29, 30, 31]
    ev = notation.events("G-2", "", "4/4", "4C+8CD(6EFG)4A")
    assert [p for p, _ in ev] == [60, 62, 64, 65, 67, 69]
    assert ev[0][1] == 1.5 and abs(ev[2][1] - 1 / 6) < 1e-9
    a = notation.events("G-2", "", "4/4", "4CDEF/GABC")
    halved = notation.events("G-2", "", "2/4", "8CDEF/GABC")
    other = notation.events("G-2", "", "4/4", "8CDEF4G8A/2BC")
    assert local_search.rhythm_agreement(a, halved) == 8
    assert local_search.rhythm_agreement(a, other) == 4


def test_local_search_edge_cases():
    """Fixes from review: mensural durations are read, a duration the decoder cannot read never
    agrees, whole-bar rests count, a clef change with '+' is not a note, and a longer agreement later
    in an incipit does not hide one at the opening. Invented examples."""
    import pae
    import notation
    import local_search
    assert pae.staff_positions("4CDF/%C+3ACE") == pae.staff_positions("4CDF/ACE")
    assert local_search.rhythm_agreement([(60, 1.0), (62, 0.0), (64, 0.0), (65, 1.0)], [(60, 1.0), (62, 1.0), (64, 2.0), (65, 1.0)]) < 4
    rest = notation.events("G-2", "", "4/4", "4CDEF/=2/4GABC")
    plain = notation.events("G-2", "", "4/4", "4CDEF/GABC")
    assert rest[3][1] == 9.0 and plain[3][1] == 1.0
    opening = [60, 62, 64, 65, 67, 69, 71, 72, 74, 76]
    later = opening + [50, 53, 57] + [40 + k for k in range(20)]
    other = [61, 63] + [40 + k for k in range(20)]
    assert local_search._agreement(opening, later) == 10
    assert local_search._agreement(opening, other) == 0


def test_local_search_rhythm_unknowns():
    """From the second review: a long note followed by a rest is not a quarter note, and a metre change
    sets the length of a following whole-bar rest. Invented examples."""
    import notation
    import local_search
    long_rest = notation.events("G-2", "", "c/", "4CEGD/0F4-AEB/4GCAD")
    plain = notation.events("G-2", "", "c/", "4CEGD/4FAEB/4GCAD")
    assert local_search.rhythm_agreement(long_rest, plain) < 8
    changed = notation.events("G-2", "", "c", "2E@3/4=/4A")
    assert changed[0][1] == 5.0
