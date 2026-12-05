# Sonatas, eighth sample, 5 December 2026

200 more anonymous sonatas, drawn at random (seed 20261205) from the 1,912 that the first seven samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md); seed 202612033,
[sonatas-sample3-2026-12-03](../sonatas-sample3-2026-12-03/README.md); seed 20261204,
[sonatas-sample4-2026-12-04](../sonatas-sample4-2026-12-04/README.md); seed 202612045,
[sonatas-sample5-2026-12-04](../sonatas-sample5-2026-12-04/README.md); seed 202612046,
[sonatas-sample6-2026-12-04](../sonatas-sample6-2026-12-04/README.md); seed 202612047,
[sonatas-sample7-2026-12-04](../sonatas-sample7-2026-12-04/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits (the root README's 3,217 is RISM's count for the same query). `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 1,500; the other 1,712 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then hand verdicts (`verdicts.py`), a
blind re-read, a literature check and an independent review by Codex. All 200 have encoded notes and are headed
Anonymus.

The rerun leaves the results, leads and local-search entries of the first 1,300 sources unchanged.

| Stage | Sources |
|---|---|
| Sampled | 200 |
| Searched | 199 (for one, 850023608, RISM's search returned HTTP 400 for its only incipit) |
| RISM's incipit search returned at least one other-source candidate | 67 |
| Leads | 35 leads on 33 sources (26 quick rule, 2 full comparison, 7 local search) |

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 1001311590 | Chelleri | quick | confirmed | a Matlock 'Sonata per il Cembalo' is 'Sonata I' of a Chelleri keyboard print in all three movements (the Giga, encoded in chords, read separately after the Codex review); a Longleat copy 'Del Sig.re Kelleri' agrees a tone lower |
| 250003510 | Pleyel | quick | confirmed | 'Sonate. 33' of a Halle keyboard book is the Andante of the Leipzig 'Sonatatine IV' (BenP 577), 22 notes |
| 400187605 | Pleyel | local | confirmed | a Basel 'Sonatina' is the Saarbrücken 'Sonata III' (BenP 331/2, 135/4) in both movements; the same Basel book holds that set's 'Sonata I' (sample 7) |
| 410006822 | Gyrowetz | quick | confirmed | the three incipits of a Fribourg '3. Sonata' are movements of Gyrowetz's 'Sonata III' and 'Sonata I' in Prague |
| 450032076 | Schmoll | quick | confirmed | a Rheda violin part is the violin of Schmoll's 'Sonata III' in Frankfurt, 12 notes and the following bar's rest |
| 451509360 | Schickhardt | quick | confirmed | no. 58 of a Wolfenbüttel flute book is the Allemande of a Schickhardt trio in Schwerin, 13 notes |
| 451509529 | Finger | quick | confirmed | no. 119 of a Wolfenbüttel woodwind book is the Grave of Finger's 'Troisieme Sonnate' in Rochester, 11 notes; a London copy marked 'Finger' agrees in E major |
| 500000640 | Schulthesius | local | confirmed | an Omiš sonata opens like the second sonata of Schulthesius's op. 1 in Montecassino, 14 notes |
| 500230725 | Pleyel | quick | confirmed | a Zagreb 'Sonatina' is a printed Pleyel keyboard arrangement (BenP 309/iiia), 20 notes |
| 500230730 | Pleyel | quick | confirmed | a Zagreb Allegretto is the keyboard arrangement of the Allegretto of the quartet BenP 312, 11 notes |
| 500230735 | Pleyel | local | confirmed | a Zagreb Andantino is the Pleyel arrangement BenP 501/2, 15 notes |
| 551002892 | Haslinger | quick | confirmed | a Prague 'Sonatina I' is the first sonatina of Haslinger's *Musikalischer Jugendfreund* in both movements |
| 700009638 | Honauer | local | confirmed | 'Sonata V' of six Brussels keyboard sonatas is the 'Sonata V.' headed Honauer in the Brussels Conservatoire, 14 notes |
| 800247909 | Paisiello | quick | confirmed | a one-movement London sonata for violin and piano is Paisiello's capriccio RobP 8.14/36, in three named copies |
| 850667212 | Rinck | quick | confirmed | a Naples organ sonata is Rinck's sonata 'ex D#. 5.' in Brixen (op. 38), 14 notes |
| 850778383 | Rauzzini | quick | confirmed | the first of six Parma sonatas for harpsichord and violin is 'Sonata I' of a Rauzzini print, 11 notes |
| 1001035489 | Wilms | quick | confirmed, disputed | 'Sonata I' of an anonymous Einsiedeln print is a Mainz sonata 'pan Wilms'; RISM's record of the print gives Steibelt as doubtful |
| 400061334 | Ruge | local | confirmed, disputed | a Sion flute part is the Posato assai of Ruge's flute duet 'Sonata 5.' in Copenhagen; the Karlsruhe record says a duet attributed to 'Ferrari' has the movement too |
| 1001311590 | Keller (Chelleri) | quick | confirmed, uncertain | the same sonata, in a Beuron copy RISM heads Keller as alleged; the reviewed composer is Chelleri |
| 250011013 | Manfredini | local | probable, disputed | the Andante of a Gotha sonata has the tune of an aria 'O Jesu amate' copied 'Authore Manfredini', 13 notes; one movement of three, and a later pencil note on the copy names Felici |
| 1001054404 | Häußler | quick | unresolved | a Berlin trio Adagio and Häußler's song 'Ein Geist der auf zur Gottheit strebt' share nine pitches in other metres |
| 850711544 | Carulli | quick | unresolved | the two-bar opening of a guitar sonata, dotted falling arpeggios, is in two Carulli minuet copies in C and a Carulli guitar duet in D; a common figure |
| 600091389 | Kzeilh | quick | unresolved | a flute theme for variations has the first 12 pitches of an organ arrangement of a Kzeilh quintet, in another rhythm |
| 119787 | Tartini | quick | unresolved | a Berkeley violin Allegro has the pitches of the finale of Tartini's concerto D. 109, in even eighths |
| 451009660 | Fränzl | quick | unresolved | a Roman popular tune, 'L'invito all'ottobrata', has the 14 pitches of a Fränzl trio finale's theme in another metre |
| 552002017 | Gasparini | full | unresolved | the fifth of six Prague trios has the 11 pitches of a two-bar Gasparini incipit, in eighths for triplets |
| 9 others | Köhler, Haydn, Telemann, Caldara, C. P. E. Bach, Donizetti, Clérambault, Guglielmi, Vanhal | full for Caldara, local for C. P. E. Bach, quick for the rest | rejected | a scale, sequence or triad figure in other values or deep inside the comparator's line, a stock sequence found under other composers too (Vanhal), or no agreeing incipit; five leads on four sources dated before the composer could have written the music |

## Blind re-read

[`blind/`](blind), built with `--new --controls 4 --review blind-2026-12-05 --seed 20261205 --batches 6` (30 items
in six batches: 23 test, 3 movement, 4 control), each batch read by a separate Claude session with no tools that saw
only `prompts/blind-reader.md` and its batch (`claude -p --tools "" --strict-mcp-config --setting-sources ""`).

- All 23 test pairs were read "same". In six of them the reader also called one or more decoys the same, each another
  copy or arrangement of the same music, now cited in the notes: for the Basel Pleyel, the Adagio in an Oberbüren
  beginners' book marked Bossart (RISM 400185542) and the Rondo in two Wrocław 'Sonatina V' arrangements and as a
  gavotte in Jadin's ballet *Die Tanzsucht* (RISM 301000585, 301000883, 553004182); for the Zagreb Allegretto, an
  anonymous Sandomierz 'Andantino Cum Variazion pour le Clavecin Mr Pleyel' (RISM 1001065742), an Eichstätt song
  'Liebesbund' (RISM 450302868) and an anonymous Brussels organ piece (RISM 704000909); for the Zagreb Andantino, a
  Gotha 'Sonata V.' and a Brussels suite of Pleyel pieces (RISM 240009457, 700007234); for the Chelleri Menuet, the
  Beuron and Longleat copies, the Dresden print, and an anonymous set of variations in Lübeck (RISM 452012760) on the
  same Menuet.
- Two movement items, the Chelleri and Keller openings, were read "same", the reader noting the same small variants
  as the notes (a grace note, a quarter split in two). The third set the Honauer Siciliana against the
  Conservatoire copy's only incipit, its Allegro moderato, and was read "different", as it had to be.
- Of the 4 controls, one was "none" and three "unsure", each with a decoy that shares a pitch line in another rhythm.

`blind.py csv` over all rounds, in the order of BLIND_ROUNDS in `tests/test_data.py` (the round added there), adds
25 rows to `data/reviewed_incipits.csv` and changes none.

The readers' note counts are their own estimates; the counts in the notes and here are decoded from the records.

[`blind2/`](blind2), built by `blind2_build.py` after the Codex review (seed 202612051, review blind-2026-12-05b):
the Matlock sonata's 6/8 Allegro (1.2.1), encoded in chords, had not been counted by the automatic comparison and
was left out of the first round. One reader read it against the Giga of the Chelleri print and of the Beuron copy
headed Keller, with two controls. Both test items were read "same" (all 10 notes of the upper voice), the reader
also calling the other Chelleri copies among the decoys the same, the Longleat one a tone lower. Of the controls,
one was "unsure"; in the other, an anonymous excerpt of the opera *Le droit du seigneur*, the reader recognised
three other anonymous copies of the air, which are not attributions. With the round added to BLIND_ROUNDS, `blind.py
csv` adds the two Giga rows and changes none.


## Literature check

[`literature/`](literature), merged in `literature-check.json`: the 19 entries confirmed as new (16 secure, the two
disputed, and the Keller lead), in three groups. No source reached gives any of the matched works to a composer
other than the ones named in the verdicts, and none identifies any of the anonymous copies, so nothing is added to
`data/literature.csv`. Results, each re-checked against the quoted snippet or the RISM record before use:

- Chelleri / Keller: Vavoulis's edition of Chelleri's keyboard music (2000) prints the sonata as Sonata No. 1 in A
  major ([Allemanda], Giga, Menuet), and lists a Stockholm 'Minuetto del Signor Kelleri' among its sources. La
  Laurencie's inventory of the Blancheton collection (1930) gives 'Keller, Cheler, Kellery, Kelleri' as spellings of
  Chelleri's name. No source gives the sonata to Heinrich Michael Keller; the Keller verdict keeps the reviewed
  composer, Chelleri, in `identity`.
- Paisiello: Squire's catalogue of the King's Music Library (1929) has an anonymous 'Sonata in one movement ('Les
  Adieux de Madame.'), for violin and pianoforte', which fits the British Library copy, though the snippet does not
  show the shelfmark it is filed under. The capriccio is RobP 8.14/36.
- Wilms: the Einsiedeln print is anonymous in RISM A/I (AN 2613), which gives Steibelt as doubtful, and, as RISM
  cites it, in Haberkamp's register (1981). No source weighs Wilms against Steibelt; Klusen's Wilms catalogue (1975) was not
  reached.
- Ruge: the Karlsruhe duet that RISM ties to Ferrari is Mus. Hs. 132, headed 'Del Sige: Ferrari' (RISM 453002094),
  which cross-references Ruge in turn; Copenhagen (Bittmann 1976, as RISM cites it) and Udine name Ruge. The attribution stays
  disputed.
- Schickhardt: Vogel's Wolfenbüttel catalogue (1890) names Schickhardt only for the book's first leaves (RISM nos.
  1-16), so no. 58 is in the unattributed part, as far as the item order shows. Lasocki's Schickhardt catalogue
  (1977) was not reached.
- Pleyel: Benton's catalogue was not reached (no preview). A study of a Zaragoza manuscript (Yáñez Navarro,
  *Anuario Musical* 2012) describes the same pairing as the Basel 'Sonatina', the Adagio of BenP 331 with the Rondo of
  BenP 135, as a Pleyel sonatina, without the Basel copy. On the Zagreb collection's date, see the note on 500230725:
  RISM's own records of the collection point later than c. 1780. A snippet of Tuksar (1993) says an item of the
  collection is identical with no. 9 of a Zagreb 'Dodici Sonatine'; which item is cut off.
- Rauzzini: Rice, *Venanzio Rauzzini in Britain* (2015), lists his op. 1 keyboard sonatas with violin (Welcker,
  1777); nothing gives them to his brother Matteo.
- Rinck: the Brixen copy is marked 'opus 38', which RISM, citing Donat, identifies as the 21 Orgelstücke (Breitkopf &
  Härtel, 1816); Eitner and Kothe list that opus. Donat's work list itself was not reached.
- Schulthesius: the Montecassino set is headed 'Tre Sonate ... Opera I' (RISM 852034704), and the matched sonata is
  its second, which RISM A/I's op. 1, three sonatas in D, A and E, fits in key.
- Gyrowetz, Haslinger, Honauer, Finger, Schmoll: no thematic catalogue reached, and no rival found.
  The Munich copy of the Gyrowetz E flat sonata cites a print under his name (RISM A/I G 5439);
  Haslinger's sonatinas are listed as his in the Whistling-Hofmeister *Handbuch* (1845).

The probable Manfredini lead was not part of the literature check, which covers confirmed leads only.

## Codex review

[`review/codex-review-1.md`](review/codex-review-1.md), from `codex exec -s read-only` with
[`review/codex-prompt-1.md`](review/codex-prompt-1.md), against origin/main (72b53f4). Each finding was checked
against the records before it was applied.

- Chelleri / Keller: the 6/8 Allegro, encoded in chords, has all 10 notes of the print's Giga in its upper voice;
  it was read blind in `blind2/` and now counts. The print's opening has 17 notes, of which the Matlock copy has the
  first 16, and its Menuet 13; the notes are corrected.
- Vanhal: rejected instead of unresolved. The 11-note sequence also opens a verset by Knecht and a chorale prelude
  by Gerber, and the symphony moves elsewhere at the next note. The attribution resolution for Němec's copy is
  removed with the lead.
- Carulli and Kzeilh: unresolved instead of rejected. The Carulli guitar incipit has all 10 notes and their rhythm in
  three Carulli copies (the note had said five); the Kzeilh theme has the arrangement's first 12 pitches in order.
- Pleyel (Basel): the Bossart book is headed Bossart, and a Christiansfeld hymn headed Mankell as Conjectural has the
  Adagio; both are adaptations, now named in the note, not rival claims. The Saarbrücken copy names Johann André as
  arranger.
- Corrected notes: the Omiš sonata is the second of the set and agrees for 14 notes; the Honauer and Schulthesius
  comparators list their further movements without notes; Paisiello's second keyboard incipit matches the Kyiv and
  Brescia copies but for one note; the Sagan and Edinburgh copies are in Sandomierz and Eichstätt, the song a
  fourth lower; the Rauzzini copy is in Stams; the Gasparini trio is no. V, the Brussels incipit 11 notes, and trios
  I-IV are headed Quirino Gasparini as Conjectural; the counts for Häußler (the turn differs), Tartini (17) and
  Fränzl (14); the rejected leads' counts, given now as the notes that sound rather than the matcher's windows; the
  Poreč pair's last 2/4 bar, which starts differently in the two copies.
- Search coverage: one source's only search returned HTTP 400 (stage table).

The review found the earlier sources' results, leads, local-search entries and verdicts unchanged from origin/main,
the merged literature file identical to its three parts, and the blind counts as reported.

So 16 of the 200 are new identifications with the composer secure (Chelleri, Pleyel five times, Gyrowetz, Schmoll,
Schickhardt, Finger, Schulthesius, Haslinger, Honauer, Paisiello, Rinck, Rauzzini), and two more are new with a
disputed attribution (Wilms, Ruge). The Keller lead is the Chelleri sonata under a heading the review takes to be
wrong. One is probable (Manfredini), six are unresolved, and nine leads on eight sources are rejected.

One more anonymous concordance came up under the automatic rule: a second duet in the two Poreč manuscripts (ZMP
11922 for oboes, ZMP 13700 for flutes) that gave sample 4 its concordance, all three movements a fourth apart.
