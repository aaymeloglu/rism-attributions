# Sonatas, seventh sample, 4 December 2026

200 more anonymous sonatas, drawn at random (seed 202612047) from the 2,112 that the first six samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md); seed 202612033,
[sonatas-sample3-2026-12-03](../sonatas-sample3-2026-12-03/README.md); seed 20261204,
[sonatas-sample4-2026-12-04](../sonatas-sample4-2026-12-04/README.md); seed 202612045,
[sonatas-sample5-2026-12-04](../sonatas-sample5-2026-12-04/README.md); seed 202612046,
[sonatas-sample6-2026-12-04](../sonatas-sample6-2026-12-04/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits. `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 1,300; the other 1,912 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then hand verdicts (`verdicts.py`), a
blind re-read, a literature check and an independent review by Codex. Of the 200 drawn, 196 had encoded notes to
search: three records (400167227, 400219170, 450203603) describe their incipits without notation, and one
(469388100) is headed Stölzel, as conjectural, with Anonymus only as a cross-reference; the sampling list has
3,212 records, while the root README's 3,217 is RISM's count for the same query.

The rerun leaves the results, leads and local-search entries of the first 1,100 sources unchanged.

| Stage | Sources |
|---|---|
| Sampled | 200 (196 with encoded notes) |
| RISM's incipit search returned at least one other-source candidate | 75 |
| Leads | 33 leads on 32 sources (27 quick rule, 4 full comparison, 2 local search) |

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 1001355327 | Jommelli | quick | confirmed | 'SONATA IV' of a London print of eight sonatas 'of Several Eminent Italian Composers' is the G major trio of a Stuttgart manuscript 'Del Sig: Nicola Jomella': Allegro, 14 notes, and Rondeau, 16; the Larghetto too, ornamented differently |
| 136770 | Bassani | local | confirmed | a continuo part, 'Sonata: 7' in manuscript additions to a Los Angeles copy of Purcell's 1683 sonatas, enters after four bars with the subject of Bassani's 'Sonata 7.ma' (HasB 5/7), 12 notes |
| 141670 | Brühl | quick | confirmed | 'Sonata 4' in a Boston keyboard convolute is 'Sonata IV.' of Brühl's six harpsichord sonatas in Dresden, 18 notes |
| 400219252 | Giordani | quick | confirmed | the keyboard part of an Engelberg quartet, 'Son. III:', is Tommaso Giordani's C major quartet 'Sonata III.' in Weimar, 19 notes, with two more copies |
| 702000330 | Montanari | quick | confirmed | 'Sonata 2:da' of a Leuven trio-sonata collection is Antonio Montanari's D major sonata a 3 in Manchester, 13 notes |
| 806250936 | Tessarini | quick | confirmed | 'Sonata 1st' in William Wordsworth's music book of 1771 is Tessarini's B flat violin sonata in Brussels in all four movements |
| 850694377 | Cimarosa | quick | confirmed | 'Sonata Prima' of four anonymous harpsichord sonatas from San Severo is no. 3 of the Cimarosa organ sonatas in the same library, 21 notes |
| 400187603 | Pleyel | quick | confirmed, uncertain | a two-movement Basel 'Sonatina' is a Pleyel keyboard arrangement (BenP 337/2 and 332/3) in both movements; one rondo witness qualifies Pleyel as alleged |
| 704002075 | Corelli | quick | confirmed, uncertain | 'Sonata dexima' of a Brussels book is the second of six Uppsala sonatas that RISM gives to Corelli only as conjectural (MarC deest), 12 notes |
| 851000021 | Chiabrano | full | confirmed, name-only | a Milan violin sonata is the Brussels sonata 'Del Signore Scabrange' (Chabran), 14 notes |
| 851002254 | Colla | quick | confirmed, name-only | an unfinished Milan organ sonata is in a harpsichord book titled 'Suonate p. il Cembalo 1781 Colla 1798', 14 notes |
| 852031788 | Ozi (Vogel) | local | confirmed, uncertain | an 'Air de Telemaque' is the 'Air de danse de la Toison d'or' that Ozi arranged for winds, 15 notes: Vogel's, and a passage of his opera was inserted in Gardel's ballet *Télémaque* |
| 240007632 | Körn | quick | confirmed, name-only, already documented | the record already cites the Berlin copy under 'Körn'; the Andante agrees, 15 notes |
| 400112629 | Vschejanski | quick | confirmed, uncertain, already documented | the Bratislava copy, headed Vschejanski as alleged, cites this one; all four movements agree |
| 450202298 | Weigl | quick | probable | 'No: 3' of 40 Eichstätt violin duets opens with no. 4 of a potpourri on Weigl's *Die Schweizer Familie*, 12 notes; two neighbouring duets open like the potpourri's nos. 1 and 3; the duet's E major Allegro is not encoded |
| 650006532 | Hoffmeister | quick | probable, disputed, already documented | a Stams flute duet titled 'Del Sig.re Hoffmeister et Pleyel' has the Menuetto and Rondo of Hoffmeister's Trio IV; the Marche and Adagio differ, the Trio is unaccounted for |
| 119777 | Ristori | quick | probable | the opening is, a minor third higher, the first violin of an aria in *Cleonice* for 16 notes, rhythm included; one incipit |
| 650006784 | Galuppi | quick | unresolved | a 6/8 rondo theme with the pitches of 'Ne' giorni tuoi felici' (*L'Olimpiade*), appoggiaturas written out; one copy of the duet is headed Monza |
| 469490000 | Hamel | quick | unresolved | the pitch line of a divertimento Andante headed 'Hamel', in other values after the first bar |
| 500500390 | Poißl | full | unresolved | the pitches of the 'Qui tollis' flute line of Poißl's E flat Mass, in 2/4 against 3/4, the turn written differently; anonymous organ versets in the same Cres library open like the sonata |
| 850019468 | Bühler | quick | unresolved | the pitches of Bühler's hymn 'Jesu dulcis memoria', in 3/8 against 2/4 |
| 550504002 | Quaglia | quick | unresolved | the E flat arpeggio, leap and paired falling eighths of the organ part of Quaglia's Tantum ergo, 11 notes, in 2/4 against 3/4 |
| 11 others | Zelenka, Luparini, Candotti, Grimm, Glauning, Rosetti, Pleyel, Stössel, Rathgeber, Sacchini, Zelter | full for Glauning and Sacchini, quick for the rest | rejected | a few notes at an offset, repeated notes, a broken chord, scales, or the same pitches in another metre and rhythm |

Four leads needed a closer look than the incipit match:

- **Ozi / Vogel.** The match is to no. 6 of Ozi's *Nouvelle suite de pièces d'harmonie* no. 22, a print of opera
  airs 'Arrangées ... par M. Ozi', where the piece is headed 'Air de danse de la Toison d'or'. The anonymous copy
  calls it 'Air de Telemaque'. A Lille library catalogue of 1839 (Google Books MiJqRH8E2l0C) lists music from
  Vogel's *Toison d'or* 'intercalée dans le ballet de Télémaque', Gardel's ballet of 1790, without saying which
  passage, which is consistent with both titles. RISM cross-references Vogel on the Ozi record. The verdict keeps RISM's heading, Ozi, in `composer` and
  puts Vogel in `identity`; the attribution is uncertain because it rests on the suite's heading and that
  catalogue, not on a Vogel copy.
- **Hoffmeister.** The parent record of the three Stams duets is titled 'Del Sig.re Hoffmeister et Pleyel', and RISM
  leaves them anonymous because they are in neither composer's catalogue (HofH deest, BenP deest). Two of no. 3's six
  incipits match Hoffmeister's Trio IV (the trio in C, the duet in D); its Marche and Adagio differ from the trio's Allegro and Poco
  Adagio, and the duet's Trio is unaccounted for. The automatic comparison also counted nine pitches from the
  Marche's tenth note against the start of the trio's Menuetto; a hand row in `data/reviewed_incipits.csv`
  (hand-2026-12-04) removes that count. The match is partial, so the verdict is probable, and the attribution is
  disputed, since the source names two composers.
- **Bassani.** The matched copies encode only the first violin; the anonymous part is the continuo, which enters after
  four bars' rest with the same subject. The sonata number (7) and key agree. Read "same" blind.
- **Corelli.** 'Sonatte nonna' of the same Brussels book (RISM 704002074, from the pilot, where its Galuppi lead was
  rejected) opens like the first of the Uppsala sonatas, one pitch apart, so the Brussels book has the first two
  Uppsala sonatas in order. That copy is not given a verdict here.

Two more finds outside the sample: the other three San Severo sonatas of Ms 464 open like nos. 9, 11 and 2 of the
Cimarosa manuscript Ms 457 (RISM 850694532, 850694533, 850694534; not yet sampled), and one new anonymous
concordance pair came up under the automatic rule: Schwerin Mus.534 and Berlin SA 4125 (6), two flute sonatas whose
Larghetto and Allegro agree. The Berlin record already cites the Schwerin copy, so it is listed as already documented.

So 7 of the 200 are new identifications with the composer secure (Jommelli, Bassani, Brühl, Giordani, Montanari,
Tessarini, Cimarosa), and five more are new with a qualified attribution: Pleyel (one alleged witness), Corelli
(conjectural), Chiabrano and Colla (surname only) and Vogel (through Ozi's arrangement). Two already documented in
RISM are confirmed: Körn and Vschejanski. Three are probable: Weigl (an arrangement of an opera number, one of two
movements encoded), Ristori (an aria's opening) and Hoffmeister (two of five movements). Five are unresolved, and
eleven leads are rejected.

## Blind re-read

[`blind/`](blind), built with `--new --controls 4 --review blind-2026-12-04h --seed 202612047 --batches 6` (24 items
in six batches: 18 test, 2 movement, 4 control), each batch read by a separate Claude session with no tools that saw
only `prompts/blind-reader.md` and its batch (`claude -p --tools "" --strict-mcp-config --setting-sources ""`).

- All 18 test pairs were read "same". Three readers also called a decoy the same, each another copy of the same
  music: an anonymous Sarnen keyboard copy of the Pleyel Amoroso (RISM 408004228); the Pleyel rondo in a Leipzig
  ballet pasticcio and two André arrangements under Compilations (RISM 201007209, 301000880, 301000582), noted
  with the earlier match 850684964; and an anonymous Brussels violin sonata marked 'Ch.' (RISM 702000434, B-Bc
  73128) for the Chiabrano. The Pleyel and Chiabrano notes now cite them.
- The two movement items were read "different": the Brussels Corelli Largo against the Uppsala Adagio, and the
  Jommelli Larghetto against the Stuttgart trio's same-numbered incipit, which is an Allegro, since the London print
  puts the Larghetto second and Stuttgart first. Codex found that error (below).
- Of the 4 controls, one was "none", two "unsure", and one (600258858, a Vienna opera arrangement whose Stamitz lead
  was rejected in the operas run) "same" with a decoy that is another anonymous source, an untitled print of the tune
  RISM standardizes as 'Un jour Lucas dans la prairie', encoded with the words 'Ça n' se peut pas' (RISM 402001992;
  the record gives two texts for the tune): an anonymous tune in two anonymous copies, not a missed composer.

A second round, [`blind2/`](blind2) (`blind2_build.py`, review blind-2026-12-04i, two tests and two controls), read
the Jommelli Larghetto against the Stuttgart Larghetto, and the Vschejanski Andante, which the automatic comparison
did not count (Sarnen has F and C sharp, Bratislava no sharps), against the Bratislava Andante: both "same". One
control was "none"; the other (570005114) "unsure" with a decoy whose arpeggios follow the same degrees in another
rhythm, which the reader called a stock texture.

`blind.py csv` over all rounds, in the order of BLIND_ROUNDS in `tests/test_data.py` (both rounds added there), adds
20 rows to `data/reviewed_incipits.csv` and changes none; the one hand row above is kept as written.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: the 13 entries confirmed as new (eight secure, five
qualified), in three groups. No source reached gives any of the matched works to another composer, and none
identifies any of the anonymous copies, so nothing is added to `data/literature.csv`. Two copies are described in
print without a composer, and a third is in a catalogue that was not reached:

- Tessarini: the British Library catalogue of Add MS 54194 lists 'five solo sonatas for a treble instrument with
  figured bass (ff. 5v-14)' with no composer. Tessarini's thematic catalogue (BCT, Besutti, Giuliani and Polazzi,
  2012) was not reached.
- Montanari: *Studi vivaldiani* (2004) describes the Leuven volume B-LVu P206 (54) as mostly anonymous, only nos.
  10 and 11 named (Di Martinelli and Vivaldi).
- Weigl: RISM cites the Eichstätt catalogue (KBM 11/2-3, pp. 377-380) for the volume; it was not reached. RISM dates
  the volume 1785-1795, before *Die Schweizer Familie* (1809), and names the copyist Zink and other hands. A later
  entry of the duets on the opera fits that, but nothing found dates it; the Weigl note says so.

Other results:

- Corelli: the MGG work list (2000) and *Arcangelo Corelli und seine Zeit* (2009) give the six Uppsala sonatas only as
  'Corelli zugeschriebene' sonatas, listed apart from the authentic works and just before the misattributions, so
  the attribution stays uncertain.
- Ozi / Vogel: the *Wind Ensemble Catalog* (1998) lists Ozi's suite no. 22 as music from *La Toison d'or*, and the
  Lille catalogue (1839) has a passage from it inserted in Gardel's *Télémaque*. Which passage is not said, so the
  'Air de Telemaque' title fits but does not prove the link. The Montecassino catalogue (2003) describes the copy,
  but no snippet showed under what heading.
- Colla: the Milan book also holds three sonatas RISM gives to Galuppi, so 'Colla' on its title page may be the
  owner or copyist. The Colla note says so, and the attribution was already name-only.
- Chiabrano: no catalogue. 'Chabran' was also used by Gaetano Chiabrano, a cellist, which the name-only attribution
  allows for.
- Pleyel: RISM ties the Saarbrücken comparator to André's *Petits Airs et Rondos* (Livre III), a three-book print
  that 19th-century dealers list. Benton's catalogue was not reached (the Internet Archive copy is restricted).
- Jommelli: the Stuttgart trio is in the Jommelli appendix of the Stuttgart manuscript catalogue. Grove's doubts
  about Walsh's 1753 Jommelli trio set do not reach it, since it is not one of those sonatas. The Longman print is
  Ivčenko 2004 no. 79, with no identification of its contents beyond RISM's Besozzi items.
- Giordani: the matched work is Tommaso Giordani's op. 3 no. 3, also printed as op. 17 no. 5 (RISM A/I G 2280).
- Bassani, Brühl, Cimarosa: no prior identification found. Charteris's article on the Los Angeles Purcell copy
  (*Notes*, 1995), which the parent record cites, was not reached; Coen's Cimarosa catalogue (1989) showed no San
  Severo source in the part seen.

## Codex review

[`review/codex-prompt-1.md`](review/codex-prompt-1.md), answered in [`review/codex-review-1.md`](review/codex-review-1.md)
(`codex exec -s read-only`). It checked the 33 leads against the cached records, and that the rerun leaves the first
1,100 sources, their leads, local-search entries and verdicts unchanged. Applied, after checking each against the
records:

- Verdicts: Ristori from unresolved to probable (16 notes of the aria's first violin, rhythm included, not 11);
  Quaglia from rejected to unresolved (the organ part continues with the same leap and paired eighths, 11 notes);
  Hoffmeister from confirmed to probable (two of five movements, the Trio unaccounted for); Weigl from confirmed to
  probable (an arrangement, its second movement, the E major Allegro that RISM's key refers to, not encoded; the
  note had taken that key for a mislabel).
- The first round's Jommelli movement item compared the London Larghetto with the Stuttgart Allegro of the same
  number, not the Stuttgart Larghetto; the second blind round read the right pair as the same, and the Vschejanski
  Andante with it.
- Note counts recounted as sounding notes: Ozi 15 (the clarinet adds the grace note), Pleyel's Rondo 12, the
  Tessarini Largo the first 9 of the Brussels incipit's 18, the Poißl Mass 12 and four grace notes against the
  sonata's 18, and the rejected Zelenka 9, Luparini eight repeated eighths, Candotti 11, Pleyel 7, Stössel 10,
  Sacchini 8 and Zelter 13.
- Facts: the Poißl sonata is in Cres, not Križevci; the Giordani copy is a sonata for flute, violin and keyboard,
  only its keyboard part held; the Ann Arbor Bassani record says its third sharp was added in transcription; the
  Saarbrücken Pleyel copy writes the Rondo's third bar with a rhythm pattern, not without values; the Hamel trio's
  title reads 'Dell Sigl: Bach'; the Galuppi duet has seven records.
- Parallels now cited: the Tessarini Allegro's pitches in a Lotti aria and an anonymous Schwerin oboe sonata; the
  Corelli Gavotta in an anonymous Cambridge gavotte; anonymous Cres versets that open like the Poißl sonata; an
  anonymous Frankfurt Allegretto against the Sacchini harp line; the Stössel sonata's existing anonymous
  concordance; the crossed-out Pleyel on the Montecassino title page.
- The denominator (196 of the 200 with encoded notes), the hand row's offset, the concordance note (Schwerin also
  encodes a Vivace), the blind control's title, and the literature wording.

Tally for the 33 leads on 32 sources: 14 confirmed (7 new and secure, 5 new and qualified, 2 already documented),
3 probable (Weigl, Ristori, Hoffmeister), 5 unresolved, 11 rejected.
