"""Unit tests for the matchers: pae.py, notation.py, local_search.py, leads.py, larue.py.

Every input is an invented Plaine & Easie string or note list, so these need no RISM cache, no export
and no network, and run in CI in well under a second (one test starts a Verovio worker process).
When a review finds a matcher bug, add the smallest case that shows it here before fixing it.
"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import local_search  # noqa: E402
import notation  # noqa: E402
import pae  # noqa: E402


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

def test_pae_letters():
    """LaRue-style letters: repeats kept, a tie merges only the same letter, chords keep their first
    note, grace notes only on request. Invented examples."""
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

def test_staff_positions_and_rhythm():
    """Local search: staff positions ignore accidentals; events merge ties, scale tuplets and drop
    graces; rhythm agreement compares duration ratios, so halved note values still agree. Invented
    examples."""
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
    """A duration the decoder cannot read never agrees, whole-bar rests count, a clef change with '+'
    is not a note, and a longer agreement later in an incipit does not hide one at the opening."""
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
    long_rest = notation.events("G-2", "", "c/", "4CEGD/0F4-AEB/4GCAD")
    plain = notation.events("G-2", "", "c/", "4CEGD/4FAEB/4GCAD")
    assert local_search.rhythm_agreement(long_rest, plain) < 8
    changed = notation.events("G-2", "", "c", "2E@3/4=/4A")
    assert changed[0][1] == 5.0


# --- notation.events: what the rhythm check reads -------------------------------------------------

def test_events_ties_graces_chords_leading_rests():
    assert notation.events("G-2", "", "4/4", "4C+8CD") == [(60, 1.5), (62, 0.5)]
    assert [p for p, _ in notation.events("G-2", "", "4/4", "8C{gDC}E4F")] == [60, 60, 64, 65]
    assert notation.events("G-2", "", "4/4", "4-8-8C^E4D") == [(60, 0.5), (62, 1.0)]


def test_events_rests_lengthen_the_note_before():
    assert notation.events("G-2", "", "4/4", "4C4-D") == [(60, 2.0), (62, 1.0)]
    assert notation.events("G-2", "", "4/4", "4CDEF/=2/4G")[3] == (65, 9.0)


def test_events_unreadable_duration_stays_unreadable():
    """Second review: a long followed by a rest was read as a one-beat note, and mensural values as
    wildcards. A long is now read (16 beats); a mensural value stays unreadable and never agrees."""
    assert notation.events("G-2", "", "c/", "4C/0F4-A")[1] == (65, 17.0)
    assert notation.events("C+1", "", "c/", "1C2-1E")[0][1] is None, "a rest must not make a mensural value readable"
    clef_mensural = notation.events("C+1", "", "c/", "1C2E1G2D1F2A1E2B1G2C1A2D")
    modern = notation.events("G-2", "", "c/", "1C2E1G2D1F2A1E2B1G2C1A2D")
    assert local_search.rhythm_agreement(clef_mensural, modern) == 0


def test_events_follow_a_metre_change():
    assert notation.events("G-2", "", "c", "2E@3/4=/4A")[0] == (64, 5.0)


def test_events_many_caches_by_content(tmp_path):
    items = [{"clef": "G-2", "keysig": "", "timesig": "4/4", "data": "4CDEF"}]
    cache = str(tmp_path / "events.jsonl")
    first = notation.events_many(items, cache)
    assert first == [[[60, 1.0], [62, 1.0], [64, 1.0], [65, 1.0]]]
    assert notation.events_many(items * 2, cache) == first * 2
    assert sum(1 for _ in open(cache)) == 1


# --- local_search: the rhythm check -------------------------------------------------------------

def test_rhythm_is_transposition_and_note_value_invariant():
    a = notation.events("G-2", "", "4/4", "'4CDE8FG/4AB''2C")
    up = notation.events("G-2", "xFC", "4/4", "'4DEF8GA/4B''C2D")  # the same tune in D major
    halved = notation.events("G-2", "", "2/4", "'8CDE6FG/8AB''4C")
    assert local_search.rhythm_agreement(a, up) == 8
    assert local_search.rhythm_agreement(a, halved) == 8


def test_rhythm_allows_a_pickup_but_not_a_late_start():
    a = [(60, 1.0), (62, 1.0), (64, 2.0), (65, 1.0), (67, 1.0), (69, 1.0), (71, 1.0), (72, 1.0), (74, 1.0)]
    pickup = [(55, 1.0)] + a
    late = [(50, 1.0)] * local_search.START + a
    assert local_search.rhythm_agreement(pickup, a) == len(a)
    assert local_search.rhythm_agreement(late, a) < 8


# --- local_search: retrieval and the pitch check ------------------------------------------------

def test_windows_skip_scales_and_figuration():
    assert local_search._windows("'8CDEFGAB''CDEF") == []  # a plain scale run
    assert local_search._windows("'8CECECECECECE") == []  # alternating thirds
    assert local_search._windows("'8CEDFEGFAGBA''C") == []  # a two-interval pattern repeated
    assert local_search._windows("'8CGEDFAGECDBG")  # a tune


def test_retrieval_reads_the_comparators_grace_notes_both_ways():
    """Second review: graces were tried on the anonymous side only, so an ornament written as a grace
    in the attributed copy and as a note in the anonymous one could never be retrieved."""
    anon = "'8CEGAGFEDC'B''C"  # the A is a note here ...
    comparator = "'8CEGq8AGFEDC'B''C"  # ... and a grace note here, too far in for the opening offset to skip
    ours = {w for i, w in local_search._windows(anon) if i < local_search.START}
    assert ours & local_search._export_windows(comparator)


def test_agreement_thresholds():
    tune = [60, 62, 64, 65, 67, 69, 71, 72, 74, 76]
    assert local_search._agreement(tune, tune) == 10
    a, b = tune[:9] + [80, 81, 79], tune[:9] + [50, 40, 30]
    assert local_search._agreement(a, b) == 0  # 9 of 12 notes: below 10, and under 80% of the shorter
    assert local_search._agreement(tune[:8], tune) == 8  # 8 notes covering all of the shorter incipit
    late = [50, 52, 53, 55] + tune
    assert local_search._agreement(late, tune) == 0  # starts too far in


# --- local_search: the lead cut -----------------------------------------------------------------

def _patch_people(monkeypatch, people):
    monkeypatch.setattr(local_search.rism, "source", lambda sid: {"sid": sid})
    monkeypatch.setattr(local_search.rism, "creator_id", lambda src: people[src["sid"]])
    monkeypatch.setattr(local_search.rism, "creator", lambda src: "Wagner, Carl (19.sc)")


def test_keep_needs_one_person_and_twelve_notes(monkeypatch):
    lead = [{"composer": "Wagner, Carl", "matched": ["1.1.1"], "sources": ["1", "2"]}]
    local = {"1": {"notes": 14}, "2": {"notes": 10}}
    _patch_people(monkeypatch, {"1": "people/30025846", "2": "people/30025846"})
    assert local_search.keep(lead, local) == lead
    _patch_people(monkeypatch, {"1": "people/30025846", "2": "people/41000446"})
    assert local_search.keep(lead, local) == [], "two people with one heading are two composers"
    assert local_search.keep(lead, {"1": {"notes": 11}}) == []
    assert local_search.keep(lead + lead, local) == []


def test_scan_cache_key_follows_the_code(monkeypatch):
    monkeypatch.setattr(local_search, "_sha1", lambda path: "export")
    key = local_search._scan_key({"1"})
    assert key == local_search._scan_key({"1"})
    assert key != local_search._scan_key({"2"})
    monkeypatch.setattr(local_search, "MIN_NOTES", local_search.MIN_NOTES + 1)
    assert key != local_search._scan_key({"1"})


def test_numbered_genre_titles_name_no_work():
    import context
    for t in ("sonata iii", "sinfonia no", "concerto", "trio ii", "sonate op", "aria", "sonata ta", "sonata a", "sonatinas", "concerti grossi", "sinfonia tia"):
        assert context.generic_title(t), t
    for t in ("didone abbandonata", "sonata la follia", "il crispo", "le coq de village", "a", "ii"):
        assert not context.generic_title(t), t


def test_reissue_supersedes_only_its_own_pair(tmp_path):
    """Rounds built with the same seed reuse item IDs; a reissue in one round must not drop a later
    round's item that shares the ID but tests another pair."""
    import json
    import blind
    def item(iid, anon, verdict_same, **extra):
        return {"item": iid, "kind": "test", "anon_id": anon, "composer": "X", "anon_incipit": "1.1.1", "expected": "A",
                "candidates": {"A": {"source": "9" + anon, "incipit": "1.1.1"}}, "outcome": "same" if verdict_same else "different",
                "same": ["A"] if verdict_same else [], "unsure": [], "review": "blind-test", **extra}
    old, new = tmp_path / "old", tmp_path / "new"
    old.mkdir(), new.mkdir()
    (old / "scored.json").write_text(json.dumps([item("AAAAA", "1", False), item("BBBBB", "1", True, reissue_of="AAAAA")]))
    (new / "scored.json").write_text(json.dumps([item("AAAAA", "2", True)]))
    out = tmp_path / "rows.csv"
    out.write_text("anon_id,composer,incipit,source,source_incipit,outcome,review,note\n")
    blind.to_csv([str(old), str(new)], out)
    rows = out.read_text()
    assert "\n1,X,1.1.1,91,1.1.1,same" in rows and "\n2,X,1.1.1,92,1.1.1,same" in rows


def test_reissue_supersedes_only_the_round_it_came_from(tmp_path):
    """Two rounds can carry the identical packet; re-reading one round's item leaves the other round's
    independent reading in place."""
    import json
    import blind
    def item(iid, same, **extra):
        return {"item": iid, "kind": "test", "anon_id": "1", "composer": "X", "anon_incipit": "1.1.1", "expected": "A",
                "candidates": {"A": {"source": "91", "incipit": "1.1.1"}}, "outcome": "same" if same else "different",
                "same": ["A"] if same else [], "unsure": [], "review": "blind-test", **extra}
    a, b, c = tmp_path / "a", tmp_path / "b", tmp_path / "c"
    for d in (a, b, c):
        d.mkdir()
    (a / "scored.json").write_text(json.dumps([item("AAAAA", False)]))
    (b / "scored.json").write_text(json.dumps([item("AAAAA", False)]))
    (c / "scored.json").write_text(json.dumps([item("CCCCC", True, reissue_of="AAAAA", reissue_round=blind._round(a))]))
    out = tmp_path / "rows.csv"
    out.write_text("anon_id,composer,incipit,source,source_incipit,outcome,review,note\n")
    blind.to_csv([str(a), str(b), str(c)], out)
    assert "\n1,X,1.1.1,91,1.1.1,same" not in out.read_text()


def test_names_composer_ignores_accents_and_finds_cited_copies():
    import context
    rec = {"id": "https://rism.online/sources/1", "notes": {"none": ["identisch mit einer Sonate von Jean-Baptiste Sénaille, siehe RISM ID no. 340000011"]}}
    assert context.names_composer("Senaillé, Jean-Baptiste (1687-1730)", rec)
    assert context.names_composer("Someone, Else", rec, ["340000011"])
    assert not context.names_composer("Someone, Else", rec, ["3400000"])
    assert not context.names_composer("Someone, Else", {"id": "https://rism.online/sources/77", "x": {"none": ["sources/77"]}}, ["77"])


def test_names_composer_needs_a_whole_word_in_a_value():
    import context
    rec = {"id": "https://rism.online/sources/5", "label": {"en": ["Sonatas"]}, "note": {"none": ["kritischer Bericht"]}}
    assert not context.names_composer("Abel, Carl Friedrich (1723-1787)", rec)
    assert not context.names_composer("Tischer, Johann Nikolaus (1707-1774)", rec)


def test_names_composer_counts_genitives():
    import context
    rec = {"id": "https://rism.online/sources/6", "note": {"none": ["von Cimarosas Infedeltà fedele"]}}
    assert context.names_composer("Cimarosa, Domenico (1749-1801)", rec)


def test_holdings_count_prints_once_and_manuscripts_by_shelfmark():
    import export
    ms = {"id": "https://rism.online/sources/11", "label": {"en": ["Sonatas; Manuscript copy; KV 311"]},
          "exemplars": {"items": [{"holdingType": "rism:ManuscriptHolding", "label": {"none": ["Lib (D-X), Ms 1"]}}]}}
    pr = {"id": "https://rism.online/sources/12", "label": {"en": ["Sonatas; Print"]},
          "exemplars": {"items": [{"holdingType": "rism:PrintHolding", "label": {"none": [f"Lib {i} (D-Y{i}), {i}"]}} for i in range(5)]}}
    bare = {"id": "https://rism.online/sources/13", "label": {"en": ["Sonatas; Manuscript copy; KV 284c"]}}
    assert export.holdings(ms) == {"Lib (D-X), Ms 1"}
    assert export.holdings(pr) == {"print, RISM 12"}
    assert export.holdings(bare) == {"RISM 13"}


def test_names_composer_skips_field_names():
    import context
    rec = {"id": "https://rism.online/sources/7", "label": {"en": ["Sonatas"]},
           "incipits": {"items": [{"summary": [{"label": {"en": ["Plaine and Easie code"]}, "value": {"none": ["4C"]}}]}]}}
    assert not context.names_composer("Plá, Juan Bautista (1720-1773)", rec)
    rec["creator"] = {"label": {"none": ["Plá, Juan Bautista"]}}
    assert context.names_composer("Plá, Juan Bautista (1720-1773)", rec)


def test_names_composer_wants_the_whole_surname_and_finds_links():
    import context
    rec = {"id": "https://rism.online/sources/7", "label": {"en": ["Sonatas"]},
           "relationships": {"items": [{"relatedTo": {"label": {"none": ["Pichler, Placidus Maria"]}}}]}}
    assert not context.names_composer("Plá, Juan Bautista (1720-1773)", rec)
    assert context.names_composer("Pichler", rec)
    rec["relationships"]["items"].append({"relatedTo": {"id": "https://rism.online/sources/240003458"}})
    assert context.names_composer("Paisible, James", rec, ["240003458"])
    rec2 = {"id": "https://rism.online/sources/8", "notes": {"none": ["siehe RISM ID no. 000104771"]}}
    assert context.names_composer("Sacchini, Antonio", rec2, ["104771"])
