# Blind re-read and literature check, 29 November 2026

Before the results go to RISM, every unqualified match not noted in RISM (125 at the start of
the day) was checked in four ways: against the live RISM records, by a blind re-read of the
incipits, by a look at the movements the automatic comparison had not counted, and against
the composers' thematic catalogues and other literature. Raw packets, answers and scores are in
[`verification-2026-11-29/`](verification-2026-11-29/).

| | Before | After |
|---|---|---|
| Unqualified, not noted in RISM | 127 | 115 (3 of them already identified in print) |
| Qualified, not noted in RISM | 13 | 22 |
| Already documented | 73 | 77 |
| Probable | 61 | 61 (one confirmed by RISM, one rejected lead promoted) |

## 1. Live RISM records

`tools/recheck.py` fetched the live record of every confirmed or probable copy marked "not
noted" (189 leads) and of each attributed copy, and compared them with the cached copies the
verdicts were made from. Three had been resolved in RISM since October. Two Winter concertos were
given Winter as composer (400196182 on 19 November, linked to the Schwerin copy; 800261899 on
16 November, "Composer identified on the basis of a manuscript in Parma", the copy this project
had matched). Schwerin recatalogued Oertzen 240006980 as 1001381138 (Mus.4059/2, formerly
Mus.2818/6), and the anonymous record no longer exists. All three are now "already documented"
(PR #10). The other records showed no substantive change; every record differs in the rendered
`incipits` field, which is API rendering drift. Results: [`live-recheck.json`](verification-2026-11-29/live-recheck.json).

## 2. Blind re-read

Each item gave a reviewer (a separate Claude instance with no tools, no access to the data and
no names) one anonymous incipit and four lettered candidates. In each test item one candidate was
the copy the verdict had matched. The others were a candidate that had failed for that anonymous
copy, where one existed, and openings in the same metre that share fewer than five pitches with
it. Thirty control items came from anonymous copies whose leads were all rejected, so nothing
should match there. Notes were given bar by bar with rhythm, decoded by Verovio
(`tools/notation.py`), as well as in Plaine & Easie. The instructions are in
[`blind/INSTRUCTIONS.md`](verification-2026-11-29/blind/INSTRUCTIONS.md).

- **Tests: 171 of 171 agreed.** Every incipit pair the automatic comparison counted, across all
  125 leads, was picked out as the same music, and no decoy was called the same. No answer was
  "unsure".
- **Controls: 29 of 30 agreed.** In the 30th the reviewer called one candidate identical, and it
  is: anonymous potpourri 450060145 (D-KNmi R 1111 R, on Lucia di Lammermoor) opens exactly as
  Diabelli's Drittes Potpourri (570010205). The lead had been rejected because the automatic
  comparison treats the opening tremolo as figuration. It is now **probable**: the Diabelli copy
  encodes only that one opening.

The decoys are mostly easy: they were chosen not to share an opening. What the test shows is
that each counted match holds up for someone who doesn't know which candidate was proposed,
reading the rhythm as well as the pitches, and that the reviewer does not pick something when
nothing matches. It is not a test of whether two copies that share an opening are the same
complete work.

## 3. Movements the automatic comparison did not count

For the 125 leads, 27 encoded anonymous incipits had a same-numbered incipit in an attributed
copy but had not counted as a match. Each was re-read blind in the same way
([`blind-movements/`](verification-2026-11-29/blind-movements/)).

- **10 more movements match**, and now count: Abel 1001356492 (the Andante, encoded without its
  B-flat key signature), Alberti 600236792, Gyrowetz 250004185 (two), Heinichen 600236796,
  Krommer 540001102, Pichl 1001220449 (two; the anonymous copy writes chords bottom-up),
  Seyffarth 469303700 and Weber 1001150759. The site's incipit counts now show the reviewed
  result, and notes that described fewer matching movements were corrected.
- **16 differ, none of them a contradiction.** Most pair incipits whose numbers do not
  correspond: opera numbers (Henneberg, Lortzing, Graun's recitative), Rameau's suite, the
  horn part of Naumann's overture where the violin part (1.1.2) is the match, and Moscheles's
  introduction, which is the Rossini aria. The three that looked like contradictions in
  multi-movement works were read by hand:
  - Méhul 201001727: the anonymous piano copy encodes the accompaniment, while the other copy's
    melody enters in bar 3.
  - Woelfl 1001083393: the anonymous violin part rests while the piano states the theme.
  - Gyrowetz 250004185: the anonymous flute part rests for 13 bars of the finale.

  The Gyrowetz note had said the print encodes no finale, which was wrong; it now says the
  finale cannot be compared. For Graun 301002142 the arrangement's 6/8 Allegro differs from the
  anonymous Presto, and the note now says it is not known whether that piece is the sinfonia's
  finale. Dieter's Adagio was already noted as unidentified.
- **1 unsure** (Senfft 540001081, a repeated-note bass).

## 4. Literature

Five research agents checked each of the 125 against the composer's thematic catalogue, LaRue's
symphony catalogue for symphonies, and other literature reachable through Google Books, Internet
Archive full text, MGG and library catalogues. They looked for conflicting attributions of the
matched work and for any earlier identification of the anonymous copy. Each finding quotes its
source ([`literature-check.json`](verification-2026-11-29/literature-check.json)). The findings
that changed the data were checked again against the sources.

**Attribution changed (9 now qualified):**
- Asplmayr 850002402, **disputed**. Most sources (MGG, Noverre's ballet lists) give Agamemnon
  vengé to Aspelmayr, but Sonneck (1914) and a 2005 study name Starzer.
- Cimarosa 210021818, **disputed**. The Rome score has the aria in sequence under Cimarosa, but
  RISM's Dresden copies call it a Dresden insertion by an unknown composer.
- Guglielmi 117437, **uncertain**. The copy is captioned "Overture in La Schiava", the London
  title of Piccinni's Gli stravaganti, whose overture was printed under Piccinni's name. Those
  prints have no incipits to compare.
- Risi 400014396, **uncertain**. Who "Paolo Risi" was is unsettled (Bernardi merges him with
  Ricci "Festoni"; LaRue files him as Paolo Riso).
- Pfeiffer 850777458, **uncertain**. The Parma copy names only "Pfeiffer", in a later hand. Which
  Pfeiffer is meant rests on RISM's authority file.
- Scarlatti 850030784, **uncertain**. The only Scarlatti copy is a mid-18th-century anthology.
  The anonymous aria sits in a Teodora clemente collection connected with Sabadini, which RISM
  suggests may contain his re-settings.
- Venturini 840002357, **uncertain**. The anonymous march is a Milan ballet piece of 1746, five
  years before Venturini's Braunschweig ballets, and the match covers 11 pitches.
- Moscheles 450060124 and Küffner 455008450, **uncertain**. Both are arrangements of opera
  themes (a "Sonatine" on Il barbiere di Siviglia, a Freischütz potpourri), and the matched
  incipit may be the opera composer's melody, which any arranger would share. The match then
  identifies the theme, not the arranger.

**Conflicts the standard catalogue considers and rejects** (kept unqualified, and cited in the
note): Rosetti 1001043744 (Murray A44 records the "Zobl" copy), Vanhal 1001247888 (Bryan D3
records a Munich copy under Haydn) and Pokorný 400003938 (Angerer D62, from the autograph, which
the title page and the 1782 catalogue file under Eisenmann). The Handel 900001801 note now says
that the music is Handel's (the Rodrigo overture, HWV 5) while the Alchemist arrangement it comes
through (now HWV Anh. B 363) is not. Smaller note corrections came from the same check: Rameau
704003663 (an "air ajouté" to Proserpine, with words a 1766 index gives to Castor et Pollux),
Woelfl 1001083393 (the anonymous print shares plate number 662 with the attributed Dalmas
edition) and Rosetti 553004821 (Murray lists an anonymous copy of C62, which could not be seen).

**Already identified:**
- Hasse 190011252 is identified in RISM itself. The record for the Stockholm volume as a whole
  (1001388887) names "Concerto IV" as Hasse's op. 3/2, though the item record is still Anonymus.
  It is now "already documented".
- Three are identified in print but not in RISM, and are labelled "Identified in print" on the
  site (`data/literature.csv`). Talbot (1976) lists Alberti 600236792 as an unattributed source
  of op. 1 no. 6. The Gasparini volume (1981), Lindgren and MGG identify Gasparini 850013313 as
  the Livorno Roderico. Duda (2000) lists the Keszthely parts, Süßmayr 530000729, under SmWV 404.

**Listed in print as anonymous (17):** for example in Kade's Schwerin catalogue (1893) and
Haas's Este catalogue (1927). Such a listing does not identify the composer, so these stay "not
noted".

**Limits.** LaRue's catalogue and several thematic catalogues (Rostirolla 1995, Bernardi 1923,
Haberkamp 1981, Squire 1927, Biegański 1968, Foster/Brook for Davaux, Rice for Gyrowetz, Hochstein
2024 for Hasse, GraunWV) were visible only as unreadable snippets or not at all. For 17 entries
no catalogue was found or none exists, and 17 are rated low confidence. "No conflict found"
means none found in what was reachable. Bernardini 1001318030 is the most likely to be identified
already: RISM cites Płoski 2019, a study of Bernardini's sources, which could not be read.

## Scope

The blind re-read covered the 125 unqualified matches not noted in RISM. The 13 originally qualified
matches, the documented, probable and unresolved rows and the anonymous concordances keep their
earlier hand review and the Codex reviews of September and October.
