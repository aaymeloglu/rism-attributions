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
| 1001084737 | Rust | quick | confirmed | the harpsichord part, all three encoded movements, against CzaR 31 (Berlin); the record had suspected a Friedrich Schneider autograph ('SchneiderS 1799, deest?') |
| 705000920 | Daniel Purcell | local | confirmed | the 'Trumpet Sonata, for Pallas' (Brussels keyboard book, 1704) against the London trumpet sonata 'Mr D Purcell', 23 notes |
| 840026928 | Edelmann | local | confirmed | BenE 1.5, four attributed copies; the record calls it an unidentified work in classical style |
| 850604535 | Clementi | local | confirmed | op. 2 no. 2 (TysC 2/2), the 'Octave Lesson' |
| 850608597 | Cardon | quick | confirmed | the E flat Allegro of the op. 9 harp sonatas (Louisville) |
| 850777547 | Rauzzini | local | confirmed | Sonata III of op. 1; the anonymous copy is also headed 'Sonata III' |
| 119780 | Schiassi | local | confirmed, disputed | the concerto op. 1 no. 6, which three Dresden copies give to 'Graun' |
| 851002370 | Antonio Terzi | quick | confirmed, already documented | the Reutte record lists this copy |
| 452515978 | Diabelli | quick | probable | a lone secondo part of WAD 283 (op. 33): accompaniment only |
| 850666937 | Boccherini | quick | probable | one bar, a triad and a scale in broken octaves, against GerB 26 |
| 850022140 | Franzaroli | quick | probable, already documented | two bars of a pastoral elevation; the Cres record notes the identical incipit |
| 11 others | Schiatti, Zoppis, Bononcini, Hauptmann, Heinichen, Bühler, J. C. F. Fischer, Tollett, Nicolai, Magnus de Füssen, Giuliani | | rejected | offset contours, other metres, a vocal line against a continuo, the Folia theme |

So 6 of the 200 are new identifications with the composer identified (Rust, Daniel Purcell, Edelmann,
Clementi, Cardon, Rauzzini), and one more with the composer disputed (Schiassi or J. G. Graun). Two new
anonymous concordances were compared by eye: a Prague Parthia and a Leipzig partita agree in all three of the
Leipzig movements (new), and two Rostock keyboard sonatas agree in three movements (already cross-referenced).

## Blind re-read

[`blind/`](blind), built with `--new --review blind-2026-12-03b --seed 202612033`: 9 test items, 1 movement item
and 4 controls, in 7 batches, each read by a separate Claude session with no tools that saw only
`prompts/blind-reader.md` and its batch.

- All 9 test pairs were read "same", and no decoy was.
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
- Daniel Purcell: his printed score of *The Judgment of Paris* (1701) has a 'Trumpet Sonata for Pallas' (Internet
  Archive OCR only), and the ITG Journal (1981, 1988) describes it with the trumpet doubled by the first violins,
  as in the London copy. The match itself is with the London copy.
- Rauzzini: the Sieber print (RISM A/I R 426) lists the op. 1 keys as C, B flat, G, A, D, F, its G major sonata
  headed 'Sonata III'.
- Boccherini: Gérard 26 is op. 5 no. 2, in Boccherini's own catalogue with autograph parts at Parma, so the work
  is authentic; the match stays probable on the evidence of one bar.
- Clementi: Tyson; Edelmann: Benton's catalogue (the number within op. 1 not visible in snippets); Cardon: no
  thematic catalogue, but MGG (1949) gives works issued as 'Cardon fils' to Jean-Baptiste; Rust: Czach's catalogue
  not reachable, the number CzaR 31 is RISM's.
- No anonymous copy is identified in print in anything reached. The Ostiglia manuscripts catalogue (Dona) seems
  never to have appeared; Duckles and Elmer's Berkeley catalogue was not checked.

## Tool change

`tools/readme_table.py` now rewrites the README sentence counting matches in two or more movements with the
sonatas included; its pattern predated them, so the sonata count there had been typed by hand.
