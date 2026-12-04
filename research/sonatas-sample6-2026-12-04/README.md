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
| Shared opening among several composers (tie before local search; 23 left without a lead) | 24 |
| Leads | 36 leads on 35 sources (31 quick rule, 1 full comparison, 4 local search) |

Two of the 36 leads, on one source, already had verdicts from the operas run: 450060124, a 'Sonatine' on *Il
barbiere di Siviglia* (Moscheles's fantasy, with Rossini's 'Una voce poco fa' as its theme). The site counts that
source under operas, the genre searched first. The other 34 were reviewed here.

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 230007415 | Telemann | quick | confirmed | a 'Sonatina. dolce.' in a Leipzig keyboard book is the Dolce of the violin sonata TWV 41:B2, 18 notes |
| 400196013 | Pleyel | quick | confirmed | a Basel 'Sonata I' for strings is the G major quartet BenP 320 (Prague arrangement): Adagio, 13 notes, and Rondo |
| 450025162 | Nicolai | quick | confirmed | no. 1 of a Hamburg keyboard collection is Valentin Nicolai's B flat sonata in Cologne, 12 notes |
| 452517200 | Corelli | quick | confirmed | three pieces in a Berlin keyboard book are op. 2 no. 2 arranged: Allemanda, Corrente, Giga |
| 500230869 | Grill | quick | confirmed | an Osijek violin sonata against Franz Grill's sonata in Warsaw, 20 notes |
| 550265356 | Bertali | quick | confirmed | an anonymous Kroměříž sonata a 13 against Bertali's 'SONATA. a: 13' of 1669 in the same collection, 13 notes |
| 600236737 | Fiorè | quick | confirmed | the Grave of a Vienna (Este) sonata is the Largo of Fiorè's church sinfonia op. 1 no. 3 (Berlin score), 14 notes |
| 704002014 | Somis | quick | confirmed, modern-copy | a Brussels first-violin part is G. B. Somis's trio sonata op. 5 no. 1, in a Berlin score set in 1922 from the print, 25 notes |
| 806350659 | Hummel | local | confirmed, name-only | a London keyboard sonata is the sonata of a Brno copy headed 'Monsieur Hummel' (RISM: J. N. Hummel), all three movements |
| 850508957 | Zipoli | quick | confirmed | the Largo of a Rome organ sonata against a London keyboard piece under Zipoli, 15 notes |
| 469388807 | Pichler | local | confirmed, name-only, already documented | a Berlin trio sonata's Allemande against a Dresden copy whose record cites the Berlin one; RISM's heading is only 'Pichler' (conjecturally J. M. Pichler) |
| 450102537 | Kalkbrenner | quick | confirmed, already documented | the record's doubtful Kalkbrenner is right: all three movements are Christian Kalkbrenner's op. 2 no. 3 (Cassel, [1784]); RISM links the name to his son Friedrich |
| 850809152 | Besozzi | quick | confirmed, already documented | Delius's Besozzi for the first two movements of a Genoa 'Sonata pastorale' is borne out by the Berkeley sonata |
| 450202320 | Pleyel | full | probable | an Eichstätt violin duet is the finale of Pleyel's F minor symphony (BenP 138; one copy labelled BenP 321) arranged, a semitone lower |
| 550264034 | Schmelzer | quick | probable | only the continuo of a Kroměříž sonata survives; its 10 notes are the continuo of Schmelzer's 'Sonata tubicinum' |
| 551002614 | Müller | quick | unresolved | the theme of a Prague sonatina's variations has the pitches of C. G. Müller's song 'Mein Thüringen' (1861), not its rhythm, and RISM dates the copy 1800-1824 |
| 900010104 | Adam | quick | probable | a Louisville cello duet has the 18 notes of an Allegro vivace in Louis Adam's piano tutor: scales, in a teaching piece |
| 453002334 | Chelleri | quick | unresolved | a flute part shares 12 pitches with an aria from Chelleri's *Dio sul Sinai*, if the appoggiaturas are sounded, in another rhythm |
| 16 others | Fasch, Martini, Bergt, Brescianello, Mikuli, John, Händel, Turrini, Beutel von Lattenberg, Palestrina, Mancini, Brixi, Niccolò Patavino, Mozart, Davaux, Sorge | | rejected | one note at the start, broken chords, a cadence or lament figure, a scale, figuration, or the same pitches in another rhythm |

Bergt and Sorge, two of the four local-search leads, are rejected: a rising third and falling scale to repeated
notes, in another metre, a figure that also opens a number in Salieri's *Il talismano*; and organ figuration that
agrees for 12 notes and diverges. Martini's Beatus vir shares 13 pitches with the
violin from its fifth note in other values, and the print is dated 1713, when Martini was seven.

So 8 of the 200 are new identifications with the composer secure (Telemann, Pleyel, Nicolai, Corelli, Grill,
Bertali, Fiorè, Zipoli), and two more are new with a qualified attribution: Somis, whose only attributed witness is
a 1922 score of the print, and Hummel, whose Brno copy says only 'Monsieur Hummel'. Three are already documented in
RISM, and the matches confirm them: Kalkbrenner (the anonymous record's doubtful name; the music identifies Christian,
not the Friedrich RISM links), Besozzi (Delius's reading), and Pichler (the Dresden record cites the Berlin copy).
Three are probable (an arrangement, a bass line and a teaching piece) and two are unresolved (Chelleri, Müller).

No new anonymous concordance candidates came up under the automatic rule, which needs two shared incipits. Two
one-incipit concordances are noted in rejection notes: the Rostock sonata of the Fasch lead and a Berlin copy whose
copyist cites the Rostock shelfmark (12 notes), and the Venice Adagio of the Davaux lead and another sonata in the same
collection (11 notes).

## Blind re-read

[`blind/`](blind), built with `--new --controls 4 --review blind-2026-12-04e --seed 202612046 --batches 6` (25 items
fill five batches: 16 test, 5 movement, 4 control), each batch read by a separate Claude session with no tools that
saw only `prompts/blind-reader.md` and its batch.

- 14 of the 16 test pairs were read "same". Telemann's was also read "same" with a decoy, an anonymous 'Dolce' in a
  keyboard book from Donaueschingen, now in Karlsruhe (RISM 450031954), with the same three bars: another anonymous copy of the movement,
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

A second round, [`blind2/`](blind2) (`blind2_build.py`, review blind-2026-12-04f, one test and two controls), set
the Basel Pleyel Rondo against the Prague copy whose Adagio it matches, as the Codex review asked: read "same", with
both controls "none". It now counts, and the Basel copy matches in two of its three incipits. Its row in
`data/reviewed_incipits.csv` carries the first round's label, blind-2026-12-04e, because `blind.py csv` labels each
anonymous incipit with its earliest reading (there, "unsure" against another Pleyel copy).

A third round, [`blind3/`](blind3) (`blind3_build.py`, review blind-2026-12-04g, three tests and two controls), read
the three Kalkbrenner movement pairs, which `--new` leaves out as already documented: all three "same". One control
was "unsure"; the other (850013314, an anonymous aria of the 1690s whose Mozart lead was rejected in the operas run)
was read "same" with a Mozart decoy whose pitches are the same sequence a minor third lower, in other values; that
lead stays rejected.

`blind.py csv` over the earlier rounds alone, in the order of BLIND_ROUNDS in `tests/test_data.py`, reproduces
`data/reviewed_incipits.csv` byte for byte; the first round adds 17 rows, the second one and the third three, and
none changes an existing row.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: the 12 entries confirmed or first written as
confirmed that were labelled new when the check was run, in three groups (Pichler has since become
comparator-record). No entry has a conflicting attribution in the sources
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
- Somis: the Berlin comparator is Maxim Husche's 1922 score of the six trio sonatas op. 5 (from the Paris print)
  and six of op. 8, so the single Brussels leaf is a first-violin part of op. 5 no. 1, not a violin sonata, and the
  attribution rests on a modern copy. No thematic catalogue was found (Burdette's dissertation was not reached).
- Fiorè: the Berlin comparator is labelled op. 1 no. 3, the church sinfonias printed at Modena in 1699. Haas's Este
  catalogue (1927) indexes 'Fiorè 130'; whether that page is this manuscript was not seen.
- Telemann: TWV 41:B2 is the second of the *Sei Suonatine per Violino e Cembalo* (1718), which opens with a Dolce.
- Nicolai: the B flat sonata is op. 11 no. 6 of the six printed by Longman & Broderip (reviewed in 1789); no
  thematic catalogue was found.
- Zipoli: RISM records the London comparator, headed 'Aria Largo', as a copy of the *Sonate d'intavolatura* (Rome,
  1716); the matched piece is probably the Aria of the B minor suite in part II, though whether the 1716 print marks
  it Largo was not seen.
- Corelli, Grill and Pleyel: no prior identification was found in the sources reached. Marx's Corelli catalogue
  gave no text on op. 2 no. 2; no Grill catalogue was found; Benton's Pleyel catalogue and Refardt's Basel catalogue
  were not reached.

## Codex review

[`review/codex-review-1.md`](review/codex-review-1.md), Codex (read-only, offline) on commit e09d7ec against
a77b7e9, from [`review/codex-prompt-1.md`](review/codex-prompt-1.md). It reproduced the seeded draw, the 73
candidate-bearing sources, the 36 leads and their rule labels, the blind archive and the CSV rows, and found the
first 900 sources and every earlier verdict unchanged. Each finding was checked against the cached records before
it was applied:

- Pichler's prior is comparator-record: the Dresden record names the Berlin copy ('D-Bsa, SA 3888, als Nr.7').
- Kalkbrenner: the print is Cassel, not Berlin; RISM's person link is Friedrich (born 1785), and the matched print
  of 1784 is Christian's op. 2 no. 3. Codex would make the prior new; it stays anonymous-record, because the
  record's own doubtful 'Kalkbrenner' is the right surname, but all three movements were read blind in the third
  round. Note counts corrected (21 of 21; 10 of 11).
- The Eichstätt Pleyel duet is the finale of the F minor symphony, BenP 138 in two prints and an arrangement
  (138/iv); only the Krzeszów parts are labelled BenP 321. Still probable.
- Somis: the comparator is a 1922 score set from the print, so the attribution is modern-copy. Hummel: the only
  attributed witness says 'Monsieur Hummel', so name-only, with RISM's identification kept in the note.
- The Basel Pleyel Rondo against the Prague copy went to the second blind round above.
- Note counts and details corrected: Nicolai (12, with the grace), Pleyel Adagio (13), Corelli (one dotted pair),
  Zipoli (one value; source titles), Schmelzer (a falling fifth), Mozart, Mikuli (violin and piano), Brescianello
  (the Adagio is in C minor), Sorge (from the chorale's third note), Adam (the duet is on p. 8, not the first; the
  tutor's grace note; the Haydn and Trento exceptions in the resolutions), and the Patavino rejection now gives the
  nine shared pitches and their other values.
- Added to rejection notes: the Rostock-Berlin and Venice one-incipit concordances, and the Mancini sonata's opening,
  which shares eight notes with the Louree of Telemann's TWV 54:F 1.
- Not applied: Codex would make Bergt unresolved because the whole figure recurs in both pieces. The same figure
  opens a number in Salieri's *Il talismano*, which makes it a common opening; the rejection stands, with that
  reason in the note.

Tally for the 34 leads reviewed here: 13 confirmed (8 new and secure, 2 new and qualified, 3 already documented), 3
probable, 2 unresolved, 16 rejected.
