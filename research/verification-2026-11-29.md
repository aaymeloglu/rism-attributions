# Blind re-read and literature check, 29-30 November 2026

Before the results go to RISM, every match not noted in RISM was checked four ways:
- against the live RISM records;
- by a blind re-read of every incipit;
- by a search for the movements the automatic comparison had not counted;
- against the composers' thematic catalogues and other literature.

An independent Codex review of the first version of this work found real problems: a leaked answer, decoys that were too easy, and several wrong notes. Everything below is the corrected second round. Raw packets, keys, answers and scores are in [`verification-2026-11-29/`](verification-2026-11-29/), with the superseded first round kept under `round1-superseded/`.

| | Before (main after PR #10) | After |
|---|---|---|
| Unqualified, not noted in RISM | 125 | 114 (3 of them already identified in print) |
| Qualified, not noted in RISM | 13 | 22 |
| Already documented | 76 | 77 |
| Probable | 60 | 62 |
| Rejected | 143 | 142 |

## 1. Live RISM records

`tools/recheck.py` fetched the live record of every confirmed or probable copy marked "not noted". It also fetched every attributed copy that agrees with it: the matched one and the further witnesses, 448 records in all. It compared each with the cached copy the verdicts were made from.

Three had been resolved in RISM since October (PR #10):
- Winter 400196182 was named on 19 November.
- Winter 800261899 was named on 16 November, "on the basis of a manuscript in Parma", which is the copy this project had matched.
- Oertzen 240006980 was recatalogued as 1001381138.

Their record pages now say so. No other substantive change was found. Every record differs in the rendered `incipits` field, which is API rendering drift.

## 2. Blind re-read

Each item gave a reviewer one anonymous incipit and four lettered candidates. The reviewer was a separate Claude instance with no tools and no access to the data. The packet showed no names, titles or RISM numbers, and the random item ID gave no hint of the item's kind. The notes were decoded bar by bar by Verovio (`tools/notation.py`), with rhythm, ties, grace notes and tuplets, and also given in Plaine & Easie. The instructions' worked example is invented.

Decoys were taken in this order:
1. Other incipits that RISM's own incipit search returns for the same three or five opening bars.
2. Candidates that had failed for that anonymous copy.
3. The most similar incipits in the compared pool.

Where the matched incipit's metre differs from the anonymous one, at least one decoy shares it.

**Tests (192): every counted incipit pair of the 137 confirmed matches not noted in RISM.**
- 190 were called the same music.
- In 24 of those the reviewer also called a rival the same. These were checked by hand:
  - Most are other copies of the same work (anonymous copies, the two Borghi overture copies, the Hasse/Röllig symphony already marked disputed).
  - Others are sets of variations or arrangements on the same borrowed theme (Weigl, Paisiello, Rossini, Bellini).
  - Two needed changes:
    - Cimarosa 270002463: a Savona keyboard copy (850694288) has the same Allegro under Paisiello's name, so the attribution is now disputed.
    - Henneberg 250000161: the aria No. 17, "Schön ist der Abend", is Mozart's "Non più di fiori" from *La clemenza di Tito* with German words. It is in the *Waldmänner* score as well, and the note now says so.
- Two were not called the same:
  - Hasse 240007711: the Solimano polonaise shares only the opening run and fanfare pitches with the conjecturally Hasse *Elephanten-Marsch*, not its rhythm, so it is now probable.
  - Henneberg 1.3.1 was unsure: it opens with a generic scale. The lead rests on its other numbers.

**Controls (30): copies whose leads were all rejected.**
- 27 had no match.
- 2 were unsure.
- 1 was a false positive: a one-bar sixteenth-note run shared by an aria ritornello and an anonymous cantata.

**How hard the test was.** For 44 tests RISM's search returns other music with the same opening, and these were the real test of discrimination. For most of the rest RISM's search finds nothing else that starts the same way. That is itself evidence the opening is distinctive, but it means the decoys there were easier. Pitch agreement alone picks the matched candidate in 157 of 192 tests. So the blind read mostly confirms the reading of rhythm and continuation, rather than choosing among close rivals.

## 3. Uncounted movements

Every encoded anonymous incipit of these leads that had not counted was re-read in two passes:
- **Single-candidate pass.** Each incipit was compared with the best-agreeing incipit of the composer's copies, plus decoys: 39 items, 8 the same.
- **Search pass.** Each incipit was compared with the four most similar incipits of the composer's copies, ranked with and without key signatures. The same-numbered incipit of the matched copy was always included. 63 items: 12 found the same music, 46 found none, 5 were unsure.

Confirmed pairs now count, and `data/reviewed_incipits.csv` sets the count in both directions. Notes that described the matching movements were rewritten to agree with the counts:
- Abel 1001356492: the Andante is encoded without its B-flat key signature.
- Graun 301002142: all three movements match. The Presto, checked by hand, differs only in its first note from the Dresden copy of the sinfonia.
- Henneberg's No. 13 finale.
- Méhul's Allegro accompaniment.
- Krommer, Heinichen, Gyrowetz, Pichl, Seyffarth and Weber.

Naumann 570005119's Allegro opens with the overture's octave tremolo but continues differently, so the note no longer claims it.

## 4. Literature

Five research agents checked each of the original 125 attributions. Their sources were:
- the composer's thematic catalogue;
- LaRue for symphonies, but his catalogue could not be read online (the Internet Archive copy is restricted);
- Google Books, Internet Archive full text, MGG and library catalogues.

They looked for conflicting attributions of the matched work and for any earlier identification of the anonymous copy. Each finding quotes its source ([`literature-check.json`](verification-2026-11-29/literature-check.json)), and every finding that changed the data was checked again against the source or the RISM record.

**Now qualified:**
- **Disputed:**
  - Asplmayr 850002402: Sonneck and a 2005 study name Starzer.
  - Cimarosa 210021818: RISM's Dresden copies call the aria an insertion by an unknown composer.
  - Pokorný 400003938: the Regensburg autograph's title page and the 1782 catalogue name Eisenmann, and LaRue lists a near-identical incipit under Eisenmann.
- **Uncertain:**
  - Guglielmi 117437: captioned with the London title of Piccinni's *Gli stravaganti*, whose printed overture has no incipit to compare.
  - Risi 400014396: the composer's identity is unsettled.
  - Pfeiffer 850777458: only a later hand gives "Pfeiffer".
  - Venturini 840002357: a Milan ballet march of probably 1746, matched over 11 pitches.
  - Moscheles 450060124 and Küffner 455008450: arrangements of opera themes, where the match may identify the theme rather than the arranger.

**Kept unqualified, with the literature cited in the note:**
- Rosetti 1001043744: Murray A44 records the "Zobl" copy and keeps the work as Rosetti's.
- Vanhal 1001247888: Bryan D3 records a Munich copy under Haydn and keeps Vanhal.
- Handel 900001801: the overture also matches the Rodrigo overture in Handel's autograph (800238136), independent of the anonymous *Alchemist* adaptation.
- Scarlatti 850030784: the Paris copy (840028796) was identified from the complete score of the opera. The first round had wrongly called the anthology the only Scarlatti copy and made the attribution uncertain.

**Already identified:**
- Hasse 190011252 is named in RISM's own record for the whole Stockholm volume (1001388887), so it is now "already documented".
- Three are identified in print but not in RISM, and are labelled "Identified in print" on the site (`data/literature.csv`):
  - Alberti 600236792 (Talbot 1976);
  - Gasparini 850013313 (the Gasparini volume of 1981, Lindgren, MGG);
  - Süßmayr 530000729 (Duda's *Nachträge und Berichtigungen*, 2012, pp. 331-332).

**Listed in print as anonymous (18).** Examples are Kade's Schwerin catalogue (1893), Haas's Este catalogue (1927) and Squire's King's Music Library catalogue. A listing without a composer does not identify the copy, so these stay "not noted". Several of the 18 are inferred from RISM's citations, and the entry itself was not seen.

**Limits.** Several catalogues were visible only as snippets or not at all:
- LaRue;
- Rostirolla 1995;
- Bernardi 1923;
- Haberkamp 1981;
- Squire 1927;
- Biegański 1968;
- Foster/Brook for Davaux;
- Rice for Gyrowetz;
- Hochstein 2024 for Hasse;
- GraunWV.

For 17 entries no catalogue was found or none exists, and 17 are rated low confidence. "No conflict found" means none found in what was reachable. Bernardini 1001318030 is the most likely to be identified already: RISM cites Płoski 2019, a study of Bernardini's sources, which could not be read.

## 5. Independent review

Codex reviewed the first version ([`codex-review-pr11.md`](verification-2026-11-29/codex-review-pr11.md)). All of its findings were checked. Each one that held was fixed, through sections 1-4 above and the following:
- the worked example that leaked an answer;
- sequential item IDs;
- easy decoys and the metre giveaway;
- controls scored "unsure" counted as clean;
- tuplets dropped by the decoder;
- the movement count that merged differently numbered movements;
- the attributed-copy count truncated at eight witnesses, now marked with a plus where the list may be incomplete;
- record headers that still said "by Anonymus" after RISM's update;
- the live check that skipped further witnesses;
- the Scarlatti, Guglielmi, Pokorný, Handel, Heinichen, Küffner, Krommer, Venturini, Rameau and Süßmayr wording.

## Scope

The blind re-read covered every confirmed match not noted in RISM. The documented, probable and unresolved rows, and the anonymous concordances, keep their earlier hand review and the Codex reviews of September and October.
