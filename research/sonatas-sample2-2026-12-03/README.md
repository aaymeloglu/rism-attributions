# Sonatas, second sample, 3 December 2026

200 more anonymous sonatas, drawn at random (seed 20261203) from the 3,112 that the first sample
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md)) left out. Both samples draw on
the list of 3,212 anonymous sonata records with incipits fetched on 1 December; RISM's subject count, in
`data/genres.json`, is 3,217. The 200 went through discover.py's search, the lead rule and the local export
search, then were reviewed like any genre: hand verdicts (`verdicts.py`), a blind re-read, a literature check
and an independent review by Codex. The site now lists sonatas as a sample of 300, and the other 2,912 are not
yet searched. `discover_sample.py` appends the 200 to `runs/sonatas/results.json`. The rerun leaves the first
100 sources' leads unchanged.

| Stage | Sources |
|---|---|
| Sampled | 200 |
| At least one other-source candidate kept after RISM's incipit search and filtering | 72 |
| Shared opening among several composers (tie, no lead) | 35 |
| Leads | 27 leads on 27 sources (16 quick rule, 3 full comparison, 8 local search) |

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 704000589 | Campioni | quick | confirmed | all three incipits, against FloC 1.6 (Berkeley and a second copy), the first two in the other order |
| 405000390 | Mozart | local | confirmed | all three incipits: the violin part of KV 376 (374d), here for flute |
| 500000641 | Schulthesius | quick | confirmed | both incipits, against his E major sonata in Munich; RISM's title says D major over four sharps |
| 1001373695 | J. G. Graun | quick | confirmed | GraunWV A:XV:13 |
| 451509495 | Finger | quick | confirmed | note for note against the Rochester collection (attribution from its table of contents) |
| 702000713 | Corelli | quick | confirmed | the organ part is the bass of the Preludio of MarC 2.11 |
| 850508636 | Galuppi | quick | confirmed | the Giga of TorG 12 |
| 850508956 | Zipoli | quick | confirmed | a B minor Allegro, titled 'Corrente' here and in a Rome copy |
| 852034768 | Hasse | local | confirmed | HocH A.47 |
| 540001753 | "Filippo" | local | confirmed, name-only | the attributed copy, in the same Novo mesto library, gives only a first name |
| 469388824 | Pichler | local | confirmed, name-only, already documented | same movement sequence; the record already cites Gronefeld and Pichler |
| 655000357 | Joseph Schmitt | full comparison | confirmed, already documented | the Warsaw record lists this copy as a concordance |
| 1001082261 | Mozart | local | probable | probably a violin accompaniment to KV 311: the Rondo theme agrees, the other two parts only by heading, key and metre |
| 850023718 | Vento | local | probable | the same ornamented opening twice, then the lines part |
| 119728 | Knecht | local | probable | 17 notes of a fugal prelude's opening, in a key a minor third higher |
| 450065102 | Senaillé | quick | probable, already documented | one shared opening; the anonymous record already names the Tokyo sonata for it |
| 806250937 | Bononcini | quick | probable | pitches of the Crispo aria 'Su questa man di latte', different rhythm |
| 850029675 | Korbmann | quick | probable | three bars, mostly a broken chord, of a contredanse |
| 600091432 | L. Hofmann | quick | unresolved | 8 notes only |
| 220032288 | Hirschberger | full comparison | unresolved | a falling scale after an octave leap, mid-phrase in a concerto |
| 7 others | Schmoll, Poelitz, Santini, Gasparini, Guida, C. H. Graun, Telemann | | rejected | turn figures, scales, broken chords, a stock chromatic subject |

So 9 of the 200 are new identifications with the composer identified (Campioni, Mozart KV 376,
Schulthesius, J. G. Graun, Finger, Corelli, Galuppi, Zipoli, Hasse), and one more with a first name only
(Filippo).

## Blind re-read

[`blind/`](blind): 19 test items, 5 movement items and 4 controls, in 10 batches. Each batch was read by a
separate Claude session with no tools that saw only `prompts/blind-reader.md` and its batch.

- 18 of 19 test pairs were read "same". The exception is Bononcini: the reader judged the aria's dotted figures
  and rests too different from the sonata's even eighths, so the match is probable, not confirmed.
- Two decoys were also called "same". Both are anonymous copies of the same music, not other composers:
  - for Bononcini, another sonata in the same London manuscript (RISM 806250940), with this Largo a fourth higher;
  - for Schulthesius, a Bologna copy of the sonata (I-Bsf FC.A.IV.1, RISM 850632251), which is in neither sample.
- The 5 movement items, for unmatched incipits of matched sources, were all read "different", as the notes say.
- All 4 controls were "none".

Three of the pairs read "same" (Vento, Senaillé, Mozart KV 311) became probable after review, because the
match covers only an opening or one part, not because the reading was wrong.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: 14 entries in two groups. No conflicting or
doubtful attribution was found.

- The Bonn anonymous record (D-BNu S 2981) already says its second movement's first five bars are those of the
  Senaillé sonata RISM 340000011. The lead tools missed this because the record spells the name 'Sénaille'.
- The Vento copy is no. 828/4 in the printed Casanatense catalogue (Rostirolla and Szpadrowska 1995). No
  snippet showed whether that catalogue names a composer.
- Not reachable: a thematic catalogue for Senaillé, Vento, Zipoli or Schulthesius; Rawson 2002 for Finger;
  Floros for Campioni; Pullman for Galuppi; Hochstein 2024 for Hasse (only the number HocH A.47, from RISM);
  and the Di Martinelli catalogue for the Corelli copy.

## Tool changes

Each has tests in `tests/test_matcher.py` or `tests/test_data.py`, except the end-of-incipit witness rule, which
needs the RISM cache and was checked by the copy-count diff below. Each was rerun over every genre, with the leads
compared field by field against the previous run. A second Codex review checked these changes; both reviews are in
[`review/`](review).

- **Composer named in the anonymous record** (`context.names_composer`). The check now ignores accents. It
  reads only catalogue content, meaning RISM's untranslated strings and the record's title, not keys or
  translated field names ('Abel' is inside 'label', 'Plá' inside 'Plaine and Easie code'). The surname must be a
  whole word or its genitive ('Beeckes'), so 'Plá' no longer matches 'Placidus'. It also finds an attributed copy
  cited by RISM id (leading zeros allowed) or linked as a related source. Across all genres four leads change, all
  real:
  - Senaillé, above.
  - Wenzel Müller 300001535 (overtures, unresolved): the record already calls the Müller copy a probable
    concordance, so its prior is now anonymous-record.
  - The Kapellmeister aus Venedig number 1001122975 (operas): the record already bases its identification on
    the two attributed copies, so its prior is now anonymous-record.
  - Handel 110018 (overtures), already anonymous-record.
- **Generic titles** (`context.generic_title`). 'Sonata III' had been read as naming KV 311, because another
  copy carries the same set number. A title made only of genre words, numbers and ordinal endings ('Sonata
  5ta.', 'Sinfonia 3tia', 'Sonatinas', 'Concerti grossi') now names no work. No other lead changed.
- **Blind rows** (`blind.py csv`). Item IDs recur across rounds built with the same seed, and a reissue in the
  November round had silently dropped three of this round's answers. A reissue now records the round and item it
  re-reads and supersedes only that reading. Older reissues, which record only the item, supersede the item with
  that ID, anonymous incipit and candidates. The archived rounds give the same CSV as before.
- **Agreeing copies** (`export.holdings`, shown on the site as "at least N attributed copies"). These were counted
  by the last part of the record label, which for some records is 'Print' or a catalogue number. Now a manuscript
  counts once by library and shelfmark, and a print once per RISM print record. An automatic witness counts if it
  agrees for eight pitches, as many as the shown match, or through the last note of its own (short) incipit. A
  witness found on review to be other music is listed in `data/rejected_witnesses.csv`. So far that is one, a
  manuscript of the KV 204 symphony whose six-pitch opening had been counted for KV 376. Counts rose on 13 published matches
  across all genres, where different prints or catalogue numbers had been merged; none fell.
