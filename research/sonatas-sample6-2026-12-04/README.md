# Sonatas, sixth sample, 4 December 2026

200 more anonymous sonatas, drawn at random (seed 202612046) from the 2,312 that the first five samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md); seed 202612033,
[sonatas-sample3-2026-12-03](../sonatas-sample3-2026-12-03/README.md); seed 20261204,
[sonatas-sample4-2026-12-04](../sonatas-sample4-2026-12-04/README.md); seed 202612045,
[sonatas-sample5-2026-12-04](../sonatas-sample5-2026-12-04/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits. `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 1,100; the other 2,112 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then hand verdicts (`verdicts.py`), a
blind re-read, a literature check and an independent review by Codex.

The rerun leaves the results, leads and local-search entries of the first 900 sources unchanged.

| Stage | Sources |
|---|---|
| Sampled | 200 |
| RISM's incipit search returned at least one other-source candidate | 73 |
| Shared opening among several composers (tie, no lead) | 24 |
| Leads | 36 leads on 35 sources (31 quick rule, 1 full comparison, 4 local search) |

Two of the 36 leads, on one source, already had verdicts from the operas run: 450060124, a 'Sonatine' on *Il
barbiere di Siviglia* (Moscheles's fantasy, with Rossini's 'Una voce poco fa' as its theme). The site counts that
source under operas, the genre searched first. The other 34 were reviewed here.

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 230007415 | Telemann | quick | confirmed | a 'Sonatina. dolce.' in a Leipzig keyboard book is the Dolce of the violin sonata TWV 41:B2, 18 notes |
| 400196013 | Pleyel | quick | confirmed | a Basel 'Sonata I' for strings is the G major quartet BenP 320 (Prague arrangement): Adagio, 12 notes, and Rondo |
| 450025162 | Nicolai | quick | confirmed | no. 1 of a Hamburg keyboard collection is Valentin Nicolai's B flat sonata in Cologne, 11 notes |
| 452517200 | Corelli | quick | confirmed | three pieces in a Berlin keyboard book are op. 2 no. 2 arranged: Allemanda, Corrente, Giga |
| 500230869 | Grill | quick | confirmed | an Osijek violin sonata against Franz Grill's sonata in Warsaw, 20 notes |
| 550265356 | Bertali | quick | confirmed | an anonymous Kroměříž sonata a 13 against Bertali's 'SONATA. a: 13' of 1669 in the same collection, 13 notes |
| 600236737 | Fiorè | quick | confirmed | the Grave of a Vienna (Este) sonata is the Largo of Fiorè's church sinfonia op. 1 no. 3 (Berlin score), 14 notes |
| 704002014 | Somis | quick | confirmed | a Brussels first-violin part is G. B. Somis's trio sonata op. 5 no. 1 (Berlin score), 25 notes |
| 806350659 | Hummel | local | confirmed | a London keyboard sonata is the Hummel sonata of a Brno copy, all three movements |
| 850508957 | Zipoli | quick | confirmed | the Largo of a Rome organ sonata against a London keyboard piece under Zipoli, 15 notes |
| 469388807 | Pichler | local | confirmed, name-only | a Berlin trio sonata's Allemande against a Dresden copy headed only 'Pichler' (conjecturally J. M. Pichler) |
| 450102537 | Kalkbrenner | quick | confirmed, already documented | the record's doubtful Kalkbrenner is right: all three movements are op. 2 no. 3 (Berlin, [1784]) |
| 850809152 | Besozzi | quick | confirmed, already documented | Delius's Besozzi for the first two movements of a Genoa 'Sonata pastorale' is borne out by the Berkeley sonata |
| 450202320 | Pleyel | full | probable | an Eichstätt violin duet is the Larghetto of Pleyel's symphony BenP 321 arranged, a semitone lower |
| 550264034 | Schmelzer | quick | probable | only the continuo of a Kroměříž sonata survives; its 10 notes are the continuo of Schmelzer's 'Sonata tubicinum' |
| 551002614 | Müller | quick | unresolved | the theme of a Prague sonatina's variations has the pitches of C. G. Müller's song 'Mein Thüringen' (1861), not its rhythm, and RISM dates the copy 1800-1824 |
| 900010104 | Adam | quick | probable | a Louisville cello duet has the 18 notes of an Allegro vivace in Louis Adam's piano tutor: scales, in a teaching piece |
| 453002334 | Chelleri | quick | unresolved | a flute part shares 12 pitches with an aria from Chelleri's *Dio sul Sinai*, if the appoggiaturas are sounded, in another rhythm |
| 16 others | Fasch, Martini, Bergt, Brescianello, Mikuli, John, Händel, Turrini, Beutel von Lattenberg, Palestrina, Mancini, Brixi, Niccolò Patavino, Mozart, Davaux, Sorge | | rejected | one note at the start, broken chords, a cadence or lament figure, a scale, figuration, or the same pitches in another rhythm |

Bergt and Sorge, two of the four local-search leads, are rejected: a falling scale with repeated notes in another
metre, and organ figuration that agrees for 12 notes and diverges. Martini's Beatus vir shares 13 pitches with the
violin from its fifth note in other values, and the print is dated 1713, when Martini was seven.

So 10 of the 200 are new identifications with the composer identified (Telemann, Pleyel, Nicolai, Corelli, Grill,
Bertali, Fiorè, Somis, Hummel, Zipoli), and one more is new with only a surname ('Pichler'). Two are already
documented in RISM, Kalkbrenner (as doubtful) and Besozzi (as Delius's reading), and the matches confirm both. Four
are probable (two arrangements, a bass line, a teaching piece) and two are unresolved (Chelleri, Müller).

No new anonymous concordance candidates came up.

## Blind re-read

[`blind/`](blind), built with `--new --controls 4 --review blind-2026-12-04e --seed 202612046 --batches 6` (25 items
fill five batches: 16 test, 5 movement, 4 control), each batch read by a separate Claude session with no tools that
saw only `prompts/blind-reader.md` and its batch.

- 14 of the 16 test pairs were read "same". Telemann's was also read "same" with a decoy, an anonymous 'Dolce' in a
  Donaueschingen keyboard book (RISM 450031954) with the same three bars: another anonymous copy of the movement,
  now cited in the verdict.
- Müller's theme (1.3.1) and second variation (1.5.1) against the song were read "different": the reader saw the
  shared rising step but not the transposed line, whose rhythm differs. The lead, first written as confirmed, is
  unresolved (see the literature check for the dates).
- Of the five movement items, Hummel's Andante con Variazioni was read "same" and now counts; Pleyel's Rondo,
  against another Pleyel copy, was "unsure" (five notes, then rests); Müller's first and third variations and the
  sonatina's Andante were "different", as expected.
- Of the 4 controls, two were "none" and one "unsure". The fourth, the Presto of an anonymous symphony whose Triebel
  lead was rejected (300234095), was read "same" with three decoys: they are three more anonymous copies of the
  same symphony (1001012913, 1001364687, 300000470), already listed as anonymous concordances, not a missed
  composer.

`blind.py csv` over the earlier rounds alone, in the order of BLIND_ROUNDS in `tests/test_data.py`, reproduces
`data/reviewed_incipits.csv` byte for byte; adding this round adds 17 rows and changes none.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: the 12 entries confirmed or first written as
confirmed without an earlier note in RISM, in three groups. No entry has a conflicting attribution in the sources
reached. Three anonymous copies are already in print, one of them identified:

- Pichler: Ágústsson ('Joseph Johann Adam of Liechtenstein, Patron of Vivaldi', *Studi Vivaldiani* 17, 2017, p. 21,
  note 71) names the Berlin copy beside the Dresden trio and takes the composer to be Johann Melchior Pichler. The
  Berlin record cites that article but still gives Anonymus; Gronefeld had listed the copy as anonymous. It is in
  `data/literature.csv` and labelled on the site. The attribution stays name-only: the Dresden copy says only
  'Pichler'.
- Bertali: Brewer (2016, table 3.5) lists A 570 as an anonymous sonata a 13 with two cornetti, c. 1670, and A 558
  as Bertali's of 1669, without linking them; Brewer also lists a second Bertali sonata a 13 (A 540), not compared
  here.
- Hummel: the British Library catalogue of Add MS 39815 lists 'Three Pianoforte sonatas, anonymous (water mark
  1805)'. Which Hummel sonata it is was not settled (Zimmerschied's and Sachs's catalogues were not reached).
- Müller: 'Mein Thüringen' is op. 25 no. 4, printed by Gerstenberger in 1861 from the autograph RISM cites, and RISM
  dates the Prague sonatina 1800-1824. That conflict, with the blind reading, makes the lead unresolved.
- Somis: the Berlin comparator is a score of the twelve trio sonatas op. 5 (Paris, 1733), so the single Brussels
  leaf is a first-violin part of op. 5 no. 1, not a violin sonata; the verdict now says so. There is no thematic
  catalogue (Burdette's dissertation was not reached).
- Fiorè: the Berlin comparator is labelled op. 1 no. 3, the church sinfonias printed at Modena in 1699. Haas's Este
  catalogue (1927) indexes 'Fiorè 130'; whether that page is this manuscript was not seen.
- Telemann: TWV 41:B2 is the second of the *Sei Suonatine per Violino e Cembalo* (1718), which opens with a Dolce.
- Nicolai: the B flat sonata is op. 11 no. 6 of the six printed by Longman & Broderip (reviewed in 1789); no
  thematic catalogue was found.
- Zipoli: RISM records the London comparator as a copy of the *Sonate d'intavolatura* (Rome, 1716); the matched
  piece is probably the Aria of the B minor suite in part II, though no source reached marks it Largo.
- Corelli, Grill and Pleyel: no prior identification was found in the sources reached. Marx's Corelli catalogue
  gave no text on op. 2 no. 2; there is no Grill catalogue; Benton's Pleyel catalogue and Refardt's Basel catalogue
  were not reached.

## Codex review

CODEX
