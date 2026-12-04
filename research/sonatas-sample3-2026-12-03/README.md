# Sonatas, third sample, 3 December 2026

200 more anonymous sonatas, drawn at random (seed 202612033) from the 2,912 that the first two samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits. `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 500; the other 2,712 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then the same review as the second
sample: hand verdicts (`verdicts.py`), a blind re-read, a literature check and an independent review by Codex.

The rerun leaves the leads of the first 300 sources unchanged. `runs/sonatas/local.json` loses five entries
from the second sample (Senaillé, Finger, Campioni, Galuppi, Zipoli): they had been written when the local search
ran before `leads.py`, and those sources' leads come from the quick rule, as before.

| Stage | Sources |
|---|---|
| Sampled | 200 |
| At least one other-source candidate kept after RISM's incipit search and filtering | 65 |
| Shared opening among several composers (tie, no lead) | 31 |
| Leads | 23 leads on 23 sources (17 quick rule, 1 full comparison, 5 local search) |

One of the 23, Benevoli on 850025478, already had a rejected verdict from the symphonies, which it shares.

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 1001084737 | Rust | quick | confirmed | the harpsichord part, all three encoded movements, against CzaR 31 (Berlin); Geiger (1997) had listed the Dessau manuscript as a Friedrich Schneider autograph, which RISM rejects |
| 705000920 | Daniel Purcell | local | confirmed | the 'Trumpet Sonata, for Pallas' (Brussels keyboard book, 1704) against the London trumpet sonata 'Mr D Purcell', 23 notes |
| 840026928 | Edelmann | local | confirmed | BenE 1.5, four attributed copies; the record calls it an unidentified work in classical style |
| 850608597 | Cardon | quick | confirmed | the E flat Allegro of the op. 9 harp sonatas (Louisville) |
| 850777547 | Rauzzini | local | confirmed | Sonata III of op. 1; the anonymous copy is also headed 'Sonata III' |
| 119780 | Schiassi | local | confirmed, disputed | the concerto op. 1 no. 6, which three Dresden copies give to 'Graun' |
| 851002370 | Antonio Terzi | quick | confirmed, already documented | the Reutte record lists this copy |
| 850022140 | Franzaroli | quick | confirmed, already documented | a pastoral elevation, opening and continuation; the Cres record notes the identical incipit |
| 850604535 | Clementi | local | probable | the Presto is op. 2 no. 2 (TysC 2/2), the 'Octave Lesson'; the four unencoded movements (Marcia, Polonese, Rondo) are not that sonata's |
| 452515978 | Diabelli | quick | probable | a lone secondo part of WAD 283 (op. 33): accompaniment only |
| 850666937 | Boccherini | quick | probable | one bar, a triad and a scale in broken octaves, against GerB 26 |
| 1001059086 | Zoppis | quick | unresolved | 14 notes of an aria tenor line, in other note values; the Prague copy also names Brixi |
| 450106317 | Heinichen | quick | unresolved | the whole nine-note Air inside a cantata movement: a short cadential phrase |
| 10 others | Schiatti, Bononcini, Hauptmann, Bühler, J. C. F. Fischer, Tollett, Nicolai, Magnus de Füssen, Giuliani (and Benevoli, from the symphonies) | | rejected | offset contours, other metres or note values, a continuo line against a voice, the Folia theme |

Magnus de Füssen is the one full-comparison lead.

So 5 of the 200 are new identifications with the composer identified (Rust, Daniel Purcell, Edelmann, Cardon,
Rauzzini), and one more with the composer disputed (Schiassi or Graun, the brother unspecified). A sixth, Clementi,
identifies one movement of a probable compilation. Two new anonymous concordances were compared by eye: a Prague
Parthia and a Leipzig partita agree in all three of the Leipzig movements (new), and two Rostock keyboard sonatas
agree in three movements (already cross-referenced).

## Blind re-read

[`blind/`](blind), built with `--new --review blind-2026-12-03b --seed 202612033`: 9 test items, 1 movement item
and 4 controls, in 7 batches, each read by a separate Claude session with no tools that saw only
`prompts/blind-reader.md` and its batch.

- All 9 test pairs were read "same", and no decoy was. Two readers' note counts are one too high (14 for
  Rauzzini, which has 13; 21 for Rust's Andante, which has 20 with its grace note); the answers are kept as given.
- The movement item (Rust's viola d'amore part against the closest incipit of his copies) was read "different".
- All 4 controls were "none".

`blind.py csv` over the earlier rounds alone reproduces `data/reviewed_incipits.csv` byte for byte; adding this
round adds 9 rows and changes none.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: 8 entries in three groups, the Boccherini probable
added by hand to test its authenticity.

- Schiassi: the concerto was printed as his op. 1 no. 6 (Amsterdam, Le Cène, plate 540/1, about 1724 per Zobeley),
  while Henzel's GraunWV Cv:XIII:158 lists it among works ascribed only to 'Graun' in insufficiently authenticated
  sources, not among the misattributions. Henzel's entry text, Fechner 1999 and Willer 1995 were not reachable, so
  the attribution stays disputed.
- Daniel Purcell: a scan of his printed score of *The Judgment of Paris* has a 'Trumpet Sonata for Pallas'
  (Internet Archive OCR only, which does not date the print), and the ITG Journal (1988) describes that sonata's
  trumpet doubled by the first violins. The London record encodes only the first violin, so the doubling there is
  not shown; the match itself is with the London copy.
- Rauzzini: the Sieber print (RISM A/I R 426) lists the op. 1 keys as C, B flat, G, A, D, F, its G major sonata
  headed 'Sonata III'.
- Boccherini: Gérard 26 is op. 5 no. 2, in Boccherini's own catalogue with autograph parts at Parma, so the work
  is authentic; the match stays probable on the evidence of one bar.
- Clementi: Tyson, cited through RISM; Edelmann: Benton's catalogue (BenE, cited by the Copenhagen record; the number
  within op. 1 not visible in snippets); Cardon: no thematic catalogue was found, but MGG (1949) gives works issued as
  'Cardon fils' to Jean-Baptiste; Rust: Czach's catalogue not reachable, the number CzaR 31 is RISM's.
- No anonymous copy is identified in print in anything reached. A volume of the Ostiglia manuscripts catalogue
  (Dona) was announced but could not be verified; Duckles and Elmer's Berkeley catalogue was not checked.

## Codex review

[`review/codex-review-1.md`](review/codex-review-1.md), on the commit before these changes, checked all 23 leads
offline against the cached records. Every point was checked against the records and applied:

- Clementi from confirmed to probable: the record lists four unencoded movements that are not op. 2 no. 2's, and
  the Paris copy joins this Presto to another sonata's finale.
- Franzaroli from probable to confirmed: both copies continue past the repeated bar with the same notes.
- Zoppis and Heinichen from rejected to unresolved: the agreement runs through the whole anonymous incipit, in other
  note values.
- Rust: the Schneider account was wrong. The Dessau collection record says Geiger (1997) listed it as a Schneider
  autograph and RISM rejects that hand.
- Schiassi: disputed with 'Graun', the brother unspecified, not Johann Gottlieb alone.
- Note counts, metres and witnesses corrected for Cardon, Edelmann, Diabelli, Boccherini, Bononcini, Magnus,
  Nicolai and Tollett, and a note reference in the Prague/Leipzig concordance; the literature section above as well.

It found the rerun clean: the first 300 sources' results, leads and verdicts are unchanged, and the blind scores,
CSV, exports and site reproduce. Not applied: its remark that Krüger proposed A. C. Kunzen for the Rostock pair from
paper evidence, which the cached record names but did not let me confirm.

## Tool change

`tools/readme_table.py` now rewrites the README sentence counting matches in two or more movements with the
sonatas included; its pattern predated them, so the sonata count there had been typed by hand.
