# Sonatas, fifth sample, 4 December 2026

200 more anonymous sonatas, drawn at random (seed 202612045) from the 2,512 that the first four samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md); seed 202612033,
[sonatas-sample3-2026-12-03](../sonatas-sample3-2026-12-03/README.md); seed 20261204,
[sonatas-sample4-2026-12-04](../sonatas-sample4-2026-12-04/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits. `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 900; the other 2,312 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then the same review as the fourth
sample: hand verdicts (`verdicts.py`), a blind re-read, a literature check and an independent review by Codex,
followed by a second, smaller blind round for pairs the review added.

The rerun leaves the results, leads and local-search entries of the first 700 sources unchanged.

| Stage | Sources |
|---|---|
| Sampled | 200 |
| At least one other-source candidate kept after RISM's incipit search and filtering | 62 |
| Shared opening among several composers (tie, no lead) | 34 |
| Leads | 21 leads on 21 sources (19 quick rule, 0 full comparison, 2 local search) |

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 1001035825 | Cirri | quick | confirmed | no. 1 of an anonymous London print, probably Welcker's, of twelve keyboard sonatas is Sonata I of Cirri's op. 1 organ sonatas, all 12 notes |
| 1001081498 | Himmel | quick | confirmed | a violin part headed 'I. SONATE' (Kozłówka print) against the violin of Himmel's 'Grand Sonate avec Violon et Violoncelle' (Munich) |
| 1001305438 | Koželuh | quick | confirmed | a Madrid keyboard sonata is PosK XII:10, 21 notes, four attributed copies |
| 201001730 | Steibelt | quick | confirmed | a Leipzig 'Sonatina' is Sonatina IV of op. 86, 21 notes |
| 400112674 | Vanhal | quick | confirmed | 'Sonate II' for piano four hands (Sarnen) is Vanhal's second four-hand sonata in Dresden (WeiV 12a.20), three movements |
| 700008118 | Mascitti | quick | confirmed | a Brussels violin sonata is op. 2 no. 9: the Andante against Sonata 9 of Vienna's Mascitti manuscript, the bass and Gavotte against 'SONATA. IX.' of Rostock's 'Opera Seconda' |
| 806251914 | Corelli | local | confirmed | 'A new Sonnata', a first violin part dated 1693 (London), is op. 3 no. 4 a tone lower, all four encoded openings |
| 852035224 | Brengeri | quick | confirmed | a Montecassino sonata for harpsichord and violin against Brengeri's 'V Sonata' in the same library, 17 notes |
| 469435400 | Pfeiffer | quick | confirmed, disputed, already documented | the record already cites the Hamburg copy, headed Handel with Graun crossed out; RISM conjectures Pfeiffer |
| 450202326 | Pleyel | quick | probable | the Andante maestoso of an Eichstätt violin duet is Pleyel's Hymne à la liberté (BenP 705), a fifth higher: an arrangement of a song |
| 500500385 | Just | quick | unresolved | a Cres sonatina's Allegretto is 11 notes of a Dresden Allegro molto under Just, a fourth higher at a quarter of the values, after an opening turn; other metre |
| 850694373 | Opletal | quick | unresolved | a C major sonatina's opening is 15 notes of Opletal's D major écossaise (Prague) a tone higher, same spacing, from its seventh note; the cadences differ |
| 9 others | Gluck, Auberlen, Duntz, Hübner, Zelter, Perissone, Lazzarini, Zumsteeg, Zwing | | rejected | shared pitches in another rhythm, broken chords, a repeated note or a stock figure |

Duntz, the other local-search lead, is rejected: the duet and his cantata both break the D major triad twice, and
within the duet's 13 notes the duet holds B across a tie where the cantata starts a 32nd-note turn.

So 8 of the 200 are new identifications with the composer identified (Cirri, Himmel, Koželuh, Steibelt, Vanhal,
Mascitti, Corelli, Brengeri). One more is already documented in RISM with the composer disputed (Pfeiffer, Handel or
Graun), one is a probable arrangement of Pleyel's Hymne à la liberté, and two are unresolved (Just, Opletal).

Three anonymous concordances were compared by eye, two of them new: a Leipzig F minor keyboard sonata (from the
volume of Karl Heinrich Ludwig Pölitz) and the sixth of eighteen in a Salzburg volume, whose record links it to C. P. E. Bach as an attributed
name though neither Helm nor Wotquenne lists it, agree in all three movements, and both records already identify it as nos. 39 and 40 of the anonymous
printed anthology *Musikalisches Mancherley* (Berlin, 1762-1763), though neither cites the other; and two Durham viol manuscripts share
an Allemande, Courante and Sarabande. Two Prague sets of guitar variations already cite each other. The README's
concordance totals now count all 37 pairs; the fourth sample's Poreč pair had not been added to them.

## Blind re-read

[`blind/`](blind), built with `--new --controls 4 --review blind-2026-12-04c --seed 202612045 --batches 5` (19 items:
13 test, 2 movement, 4 control), each batch read by a separate Claude session with no tools that saw only
`prompts/blind-reader.md` and its batch.

- All 13 test pairs were read "same". Two of Vanhal's were also read "same" with a decoy:
  - the finale against an anonymous four-hand Allegro at Oberbüren (CH-OB MS 4, RISM 400227408), which has the same
    13 notes: another copy of the same movement, which this sample does not include. The Codex review found that an
    anonymous Adagio in the same manuscript (RISM 400227407) has all 16 notes of the second Adagio, so CH-OB MS 4
    holds two movements of the sonata; the Vanhal verdict now says so, outside this sample's tally;
  - the second Adagio against the Adagio of a Brno copy of Anton Wranitzky's quartet 'Op. 4 ... Nro. 6', four bars of
    quarter notes with the same intervals, a minor sixth lower in sounding pitch (A4 against F5), whose rhythm
    diverges in the fifth bar. Vanhal's sonata matches in three movements, so that is a shared simple figure, not a
    second source.
- The two movement items were read "different": the Kozłówka Rondo against incipit 1.1.2 of the Munich Himmel trio,
  and the Sarnen Allegro against Dresden's single 'Adagio Allegro' incipit, which encodes only the Adagio. Neither
  pair is claimed as a match.
- All 4 controls were "none".

[`blind2/`](blind2), built by [`blind2_build.py`](blind2_build.py) after the Codex review (review `blind-2026-12-04d`,
seed 202612046): three test pairs outside what the search had matched, with decoys chosen as `blind.py` chooses
them, and two controls, read the same way in one batch.

- Mascitti's bass (1.1.2) and Gavotte (1.2.1) against the Rostock copy of op. 2 no. 9 (RISM 1001152605, 1.1.2 and
  1.4.1) were both read "same". For the Gavotte the reader was unsure of two decoys, one with the same ten pitches
  in other values and one a fourth lower that stops at a cadence.
- Pfeiffer's finale (1.4.1) against the Hamburg copy's (450015035, 1.4.1) was read "unsure": the Hamburg incipit
  has five notes, the opening turn only. It stays uncounted, so the Pfeiffer page shows 3 of 4.
- One control was "none". The other was a near miss called "same": the finale of a Schwerin flute concerto
  (240004852, 1.3.1), whose Vivaldi lead was rejected in the concertos run, against the finale of a keyboard
  arrangement of op. 4 no. 5 (806532833, 1.3.1), the scale and arpeggio of Vivaldi's second bar in the same rhythm a
  fourth apart, the anonymous copy starting one bar later. The concerto's first two movements are not op. 4 no. 5,
  so the rejection is kept for now; whether its finale borrows Vivaldi's theme is open.

`blind.py csv` over the earlier rounds alone, in the order of BLIND_ROUNDS in `tests/test_data.py`, reproduces
`data/reviewed_incipits.csv` byte for byte; the two rounds add 13 and 3 rows and change none.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: 11 entries in three groups, the eight new
identifications of this sample and three from the fourth sample that became confirmed after its literature check
(Pleyel 112874, Koželuh 852035218, Kindermann). No entry has a conflicting or doubtful attribution in the sources
reached, and no anonymous copy is identified in print under the composer.

- Cirri: op. 1 is his *Dodici Sonate per l'Organo*, printed in London by Welcker (RISM A/I C 2531). RISM A/I's
  anonymous series already lists the Cesena print as AN 2637, '12 Sonate per organo', 27 pages with a Welcker
  catalogue; RISM's record gives the imprint as '[London, Peter Welcker?]', so probably Welcker's, so it was in print as anonymous; that it is a copy of Cirri's op. 1 without a title page is a likely
  reading, not a published one, and only its first sonata is encoded.
- Corelli: the British Library's own catalogue of Add MS 63627 lists Corelli sonatas on other folios and 'an
  anonymous new Sonnata ... 1693' separately, so this identification appears to be new. Herissone (2013) and Shay
  and Thompson (2006) discuss the manuscript; what they say of this sonata was not visible.
- Mascitti: a snippet of Haas (1927) lists 'Mascitti, op. 2, 1706 ... 15 Sonate da camera' for the Vienna (Este)
  manuscript, which would make Sonata 9 op. 2 no. 9. The Codex review found what the literature check had not: a
  Rostock manuscript of Mascitti's 'Opera Seconda' (RISM 1001152605) whose 'SONATA. IX.' agrees with Brussels in
  three incipits, so op. 2 no. 9 now rests on RISM records. The Brussels manuscript is cited elsewhere only as a
  violin and bass book dated 1759.
- Vanhal: RISM's second copy, at New Haven ('Sonatino 2', RISM 900009668), has F major as its record key, and its
  three incipits are encoded with no signature, one flat and one flat; but the pitches are those of Dresden and
  Sarnen, whose outer movements are in C and whose middle Adagio is in F. Weinmann's catalogue was identified but not
  readable.
- Pleyel 112874: an excerpt the agent attributed to Graue (1979), though the archived citation does not name him,
  says Imbault's 1788 notice repudiates earlier versions of 'evidently' nos. 348, 350 and 351, not 346; and RISM A/I lists the fourth of Bisch's André *Pièces d'harmonie* in C, as the Austin copy is.
- Kindermann: Schreiber (1913) lists the 'Canzon seconda sopra Aria Francesa' as his, which identifies the shared
  tune. The Paris copy is 61st in RISM's list of the Rost codex's items, its incipit labelled LV; RISM identified
  other anonymous pieces of the codex from Eddy (1984), whose entry for this one was not seen.
- Brengeri, Himmel, Steibelt and the two Koželuh copies: no prior identification was found in the sources reached.
  Poštolka's Koželuh catalogue was not readable; the Montecassino catalogue of Insom, Artico and Avagliano was
  partly readable, and Ciccone lists a single Brengeri sonata without a shelfmark. Neither the Madrid library's own
  heading for the first Koželuh copy nor the Montecassino '/23' entry for the second was verified.

## Codex review

[`review/`](review): the prompt and Codex's report on commit 6a45496 (the first run was cut off by a crash and
rerun). It found all nine confirmed work matches sound, with their attribution and prior labels, and Pleyel a
probable arrangement. Each point was checked against the cached records and applied, with corrections where the report itself
was off (the Perissone match is in the madrigal's seconda parte; collapsed-pitch counts replace two attack counts):

- Just and Opletal moved from rejected to unresolved: their notes had called each match one note at an offset,
  but Just shares 11 successive notes in diminution and Opletal 15 notes a tone apart.
- Mascitti: the Rostock copy of op. 2 no. 9, which the search had not returned, agrees in the bass and the Gavotte
  too; both pairs were read blind (`blind2/`) before the page counted them.
- Corelli: the London incipits have 19, 9, 9 and 19 notes, not 20 in the Presto; the Largo and Presto each differ
  in one note, and the note now says which.
- Pleyel's comparator is the Ulm copy (D-Ua H Wagner 12, headed 'Chant'), not Augsburg.
- Pfeiffer's finale: Codex proposed counting it; read blind, the five-note Hamburg incipit was "unsure", so it is
  not counted.
- Concordances: the Leipzig volume was Pölitz's, not Poelchau's, and both records already name the printed source;
  the Prague note now runs through variations III and IV.
- The rejection notes for Gluck, Hübner, Perissone, Auberlen, Lazzarini, Duntz and Zelter now give the rhythmic
  reason for rejecting shared pitches instead of "one note at an offset".
- The committed site export predated the blind round's review rows (13 incipits without their `review`). It is
  re-exported, and a new test, `test_exported_incipits_carry_their_review`, fails when an export misses a reviewed
  row.
- The literature section is qualified as above.

Final tally for the 200: 9 confirmed (8 new and secure, 1 already documented and disputed), 1 probable, 2
unresolved, 9 rejected; 3 anonymous concordances, all the same music, one already cross-referenced.
