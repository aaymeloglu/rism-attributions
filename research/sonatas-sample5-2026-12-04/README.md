# Sonatas, fifth sample, 4 December 2026

200 more anonymous sonatas, drawn at random (seed 202612045) from the 2,512 that the first four samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md); seed 202612033,
[sonatas-sample3-2026-12-03](../sonatas-sample3-2026-12-03/README.md); seed 20261204,
[sonatas-sample4-2026-12-04](../sonatas-sample4-2026-12-04/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits. `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 900; the other 2,312 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then the same review as the fourth
sample: hand verdicts (`verdicts.py`), a blind re-read, a literature check and an independent review by Codex.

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
| 1001035825 | Cirri | quick | confirmed | no. 1 of an anonymous Welcker print of twelve keyboard sonatas is Sonata I of Cirri's op. 1 organ sonatas, all 12 notes |
| 1001081498 | Himmel | quick | confirmed | a violin part headed 'I. SONATE' (Kozłówka print) against the violin of Himmel's 'Grand Sonate avec Violon et Violoncelle' (Munich) |
| 1001305438 | Koželuh | quick | confirmed | a Madrid keyboard sonata is PosK XII:10, 21 notes, four attributed copies |
| 201001730 | Steibelt | quick | confirmed | a Leipzig 'Sonatina' is Sonatina IV of op. 86, 21 notes |
| 400112674 | Vanhal | quick | confirmed | 'Sonate II' for piano four hands (Sarnen) is Vanhal's second four-hand sonata in Dresden (WeiV 12a.20), three movements |
| 700008118 | Mascitti | quick | confirmed | a Brussels violin sonata against Sonata 9 of Vienna's Mascitti manuscript; small variants after 12 notes |
| 806251914 | Corelli | local | confirmed | 'A new Sonnata', a first violin part dated 1693 (London), is op. 3 no. 4 a tone lower, all four movements |
| 852035224 | Brengeri | quick | confirmed | a Montecassino sonata for harpsichord and violin against Brengeri's 'V Sonata' in the same library, 17 notes |
| 469435400 | Pfeiffer | quick | confirmed, disputed, already documented | the record already cites the Hamburg copy, headed Handel with Graun crossed out; RISM conjectures Pfeiffer |
| 450202326 | Pleyel | quick | probable | the Andante maestoso of an Eichstätt violin duet is Pleyel's Hymne à la liberté (BenP 705), a fifth higher: an arrangement of a song |
| 11 others | Gluck, Auberlen, Duntz, Hübner, Just, Zelter, Perissone, Lazzarini, Zumsteeg, Zwing, Opletal | | rejected | one note at an offset, broken chords, a repeated note, a sequence, or the same pitches in another rhythm |

Duntz, the other local-search lead, is rejected: the duet and his cantata both break the D major triad twice.

So 8 of the 200 are new identifications with the composer identified (Cirri, Himmel, Koželuh, Steibelt, Vanhal,
Mascitti, Corelli, Brengeri). One more is already documented in RISM with the composer disputed (Pfeiffer, Handel or
Graun), and one is a probable arrangement of Pleyel's Hymne à la liberté.

Three anonymous concordances were compared by eye, two of them new: a Leipzig F minor keyboard sonata (Poelchau
collection) and the sixth of eighteen in a Salzburg volume, whose record links it to C. P. E. Bach as an attributed
name though neither Helm nor Wotquenne lists it, agree in all three movements; and two Durham viol manuscripts share
an Allemande, Courante and Sarabande. Two Prague sets of guitar variations already cite each other. The README's
concordance totals now count all 37 pairs; the fourth sample's Poreč pair had not been added to them.

## Blind re-read

[`blind/`](blind), built with `--new --controls 4 --review blind-2026-12-04c --seed 202612045 --batches 5` (19 items:
13 test, 2 movement, 4 control), each batch read by a separate Claude session with no tools that saw only
`prompts/blind-reader.md` and its batch.

- All 13 test pairs were read "same". Two of Vanhal's were also read "same" with a decoy:
  - the finale against an anonymous four-hand Allegro at Oberbüren (CH-OB MS 4, RISM 400227408), which has the same
    13 notes: another copy of the same movement, which this sample does not include;
  - the second Adagio against the Adagio of a Brno copy of Anton Wranitzky's quartet 'Op. 4 ... Nro. 6', the same four bars of
    quarter notes a major third higher until the fifth bar. Vanhal's sonata matches in three movements, so that is
    a shared simple figure, not a second source.
- The two movement items were read "different": the Kozłówka Rondo against incipit 1.1.2 of the Munich Himmel trio,
  and the Sarnen Allegro against Dresden's single 'Adagio Allegro' incipit, which encodes only the Adagio. Neither
  pair is claimed as a match.
- All 4 controls were "none".

`blind.py csv` over the earlier rounds alone, in the order of BLIND_ROUNDS in `tests/test_data.py`, reproduces
`data/reviewed_incipits.csv` byte for byte; adding this round adds 13 rows and changes none.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: 11 entries in three groups, the eight new
identifications of this sample and three from the fourth sample that became confirmed after its literature check
(Pleyel 112874, Koželuh 852035218, Kindermann). No entry has a conflicting or doubtful attribution in the sources
reached, and no anonymous copy is identified in print under the composer.

- Cirri: op. 1 is his *Dodici Sonate per l'Organo*, printed in London by Welcker (RISM A/I C 2531). RISM A/I's
  anonymous series already lists the Cesena print as AN 2637, '12 Sonate per organo', 27 pages with a Welcker
  catalogue, so it was in print as anonymous; that it is a copy of Cirri's op. 1 without a title page is a likely
  reading, not a published one, and only its first sonata is encoded.
- Corelli: the British Library's own catalogue of Add MS 63627 lists Corelli sonatas on other folios and 'an
  anonymous new Sonnata ... 1693' separately, so this identification appears to be new. Herissone (2013) and Shay
  and Thompson (2006) discuss the manuscript; what they say of this sonata was not visible.
- Mascitti: a snippet of Haas (1927) lists 'Mascitti, op. 2, 1706 ... 15 Sonate da camera' for the Vienna (Este)
  manuscript, which would make Sonata 9 op. 2 no. 9; not confirmed, and the Brussels manuscript is cited elsewhere
  only as a violin and bass book dated 1759.
- Vanhal: RISM's second copy, at New Haven ('Sonatino 2', RISM 900009668), is headed F major, but its incipits are
  in C, as in Dresden and Sarnen; F is the key of the middle Adagio. Weinmann's catalogue was identified but not
  readable.
- Pleyel 112874: Graue (1979) says Imbault's 1788 notice repudiates earlier versions of nos. 348, 350 and 351, not
  346; and RISM A/I lists the fourth of Bisch's André *Pièces d'harmonie* in C, as the Austin copy is.
- Kindermann: Schreiber (1913) lists the 'Canzon seconda sopra Aria Francesa' as his. The Paris copy is no. 61 of
  the Rost codex, whose anonymous pieces RISM identified from Eddy (1984); this one stays anonymous there.
- Brengeri, Himmel, Steibelt and the two Koželuh copies: no thematic catalogue was readable (Poštolka's for
  Koželuh, the Montecassino catalogue of Insom, Artico and Avagliano for Brengeri and the second Koželuh), and none
  of the copies is cited.

## Codex review

CODEX
