# Blind re-read and literature check, 29-30 November 2026

Before the results go to RISM, every match not noted in RISM was checked four ways:
- against the live RISM records;
- by a blind re-read of every incipit;
- by a search for the movements the automatic comparison had not counted;
- against the composers' thematic catalogues and other literature.

Three independent Codex reviews found real problems in earlier versions of this work: a leaked answer, decoys that were too easy, decoder errors, failed pairs still counted, overcounted copies and several wrong notes. All of these are fixed below. Raw packets, keys, answers, scores and both reviews are in [`verification-2026-11-29/`](verification-2026-11-29/), with the superseded first round kept under `round1-superseded/`.

| | Before (main after PR #10) | After |
|---|---|---|
| Composer identified, not noted in RISM | 125 | 115 (3 of them already identified in print) |
| Composer uncertain, not noted in RISM | 13 | 20 |
| Already documented | 76 | 77 |
| Probable | 60 | 62 |
| Rejected | 143 | 143 |

## 1. Live RISM records

`tools/recheck.py` fetched the live record of each of the 184 anonymous copies with a confirmed or probable match marked "not noted". It also fetched every attributed copy the lead compared or cites, 482 distinct records: the matched copy, the automatic witnesses, the reviewed pairs, the composer's compared copies and every RISM number in the note. Each was compared with the cached copy the verdicts were made from.

Three anonymous copies had been resolved in RISM since October (PR #10):
- Winter 400196182 was named on 19 November.
- Winter 800261899 was named on 16 November, "on the basis of a manuscript in Parma", which is the copy this project had matched.
- Oertzen 240006980 was recatalogued as 1001381138.

Their record pages say so. Two other changes bear on attributions, and the notes now cite them:
- The live record of Vanhal's Rudolstadt copy (280002186) transcribes a first-hand oboe part titled "Del Sigl Vanhall" (Vanhal 1001247888).
- The live record of the Wolf copy (280002206) says the cover credit "composta di E. W. Wolf" is in a third hand (Wolf 220017253).

Český Krumlov shelfmarks were reformatted ("serie W, No ..."). Every record differs in the rendered `incipits` field, which is API rendering drift.

## 2. Blind re-read

Each item gave a reviewer one anonymous incipit and up to four lettered candidates. The reviewer was a separate Claude instance with no tools and no access to the data. The packet showed no names, titles or RISM numbers, and the random item ID gave no hint of the item's kind. The notes were decoded bar by bar by Verovio (`tools/notation.py`), with rhythm, ties, grace notes and tuplets, and also given in Plaine & Easie. The instructions' worked example is invented.

Decoys were taken in this order:
1. Other incipits that RISM's own incipit search returns for the same three or five opening bars.
2. Candidates that had failed for that anonymous copy.
3. The most similar incipits in the compared pool.

**Decoder fix and re-issue.** The decoder at first dropped the grace-note marking inside grouped grace notes. It also, following Verovio, replayed a repeated bar (`i`) with the octave in force at the end of the previous bar. Both are fixed. The 42 items in which any reading changed (31 test, control and movement items, 11 search items) were re-issued blind with corrected notes, the same candidates and new IDs, and their new answers replace the old ones. The two re-issue packets happen to reuse each other's item IDs; they were answered and scored separately.

**Counting rule.** A pair counts only if every blind reading of it was "same". A counted pair that any reading judged "unsure" or "different" is recorded as such in `data/reviewed_incipits.csv` and no longer counts.

**Tests: every incipit pair the automatic comparison counted, 192 pairs.** With the movement passes and one pair checked by hand (the Graun Presto), the confirmed matches not noted in RISM now count 202 pairs.
- 190 were called the same music.
- In 24 of those the reviewer also called a rival the same, and each was checked by hand:
  - Most are other copies of the same work: anonymous copies, the two Borghi overture copies, and the Hasse/Röllig symphony.
  - Others are variation sets or arrangements on the same borrowed theme (Weigl, Paisiello, Rossini, Bellini).
  - Four needed changes:
    - Henneberg 250000161 contains Mozart's "Non più di fiori" (No. 17) with German words, and its Septetto opening also appears in a Sperger autograph, so the attribution is now shared.
    - Vanhal 1001356080's Variation I matches a set "composées par W. M. G." (450067070), so it is now disputed.
    - Cimarosa 270002463: a Savona keyboard copy under Paisiello's name shares only the opening four bars and continues differently. The note says so, and the composer stays identified.
    - Canthal 455018503 is now rejected: the shared Larghetto is "Casta diva", Bellini's melody, and the anonymous copy names André as arranger. This was found by the literature check (section 4).
- Two were not called the same:
  - The Hasse Solimano polonaise (240007711) shares only pitches, not rhythm, with the conjecturally Hasse *Elephanten-Marsch*. It now shows 0 of 1 and is probable.
  - Henneberg 1.3.1 was unsure (a generic scale) and no longer counts: 10 of 11.

**Controls (30): copies whose leads were all rejected.**
- 27 had no match.
- 2 were unsure.
- 1 was a false positive: a one-bar sixteenth-note run shared by an aria ritornello and an anonymous cantata.

**Limits of the test.**
- For 44 tests RISM's search returns other music with the same opening, and these were the real test of discrimination. For most of the rest RISM's search finds nothing else that starts the same way. That is evidence the opening is distinctive, but it means the decoys there are easier.
- Pitch agreement alone picks the matched candidate in 157 of 192 tests.
- The pool decoys were not matched for key signature: choosing the only candidate in the anonymous key signature picks the match in 99 of the 104 tests where that rule gives a single answer.
- In one movement item (JGCLF) the metre safeguard failed.
- Some items have fewer than four candidates: 15 incipits never appeared with four. Toeschi 400007392's Andante and Presto each had a single candidate.
- In one search item (ZWLQS, Asplmayr 850002402) the reviewer left one candidate unanswered; the scorer records it as unanswered, and no candidate in that item was called the same.

So the blind read confirms each counted pair as the same music on rhythm and continuation, read without names. It does not show that a reviewer could pick that pair out of close rivals. Reviewers' `notes_agreeing` counts are sometimes impossible, higher than the notes shown, and are not used anywhere.

## 3. Uncounted movements

Every encoded anonymous incipit that had not counted was re-read in two passes:
- **Single-candidate pass.** Each incipit was compared with the best-agreeing incipit of the composer's copies, plus decoys.
- **Search pass.** Each incipit was compared with up to four of the most similar incipits of the composer's copies, ranked with and without key signatures. The same-numbered incipit of the matched copy was always included. 24 of the 63 search items had no single-candidate pass, because that pass required three agreeing pitches.

A pair now counts only under the rule above, so pairs that one pass called the same and another unsure do not count. Those are Krommer 540001102's Adagio, Méhul 201001727's Allegro and Seyffarth 469303700's finale incipit; the Seyffarth finale's agreement rests on the September manuscript check. Graun 301002142's Presto was checked by hand and differs from the Dresden copy of the sinfonia only in its first note. Diabelli 450060145's bass (1.1.2) doubles the matched treble and was added by hand.

Notes that describe matching movements were rewritten to agree with the counts. A failed reading is shown on a record page only for a pair the method had counted, or one some reading called the same. A candidate that was merely the closest other incipit is not shown as a mismatch.

## 4. Literature

Research agents checked every confirmed match not noted in RISM: the original 125, then 12 of the 13 already marked composer uncertain. The thirteenth, the Hasse polonaise 240007711, is now probable and was not checked. Their sources were:
- the composer's thematic catalogue;
- LaRue for symphonies, though his catalogue could not be read online (the Internet Archive copy is restricted);
- Google Books, Internet Archive full text, MGG and library catalogues.

They looked for conflicting attributions of the matched work and for any earlier identification of the anonymous copy. Each finding quotes its source ([`literature-check.json`](verification-2026-11-29/literature-check.json), 138 entries for 137 copies; the Hasse/Röllig symphony has one entry per composer). Every finding that changed the data was checked again against the source or the RISM record.

**Now marked composer uncertain:**
- **Disputed:**
  - Asplmayr 850002402: Sonneck and a 2005 study name Starzer.
  - Cimarosa 210021818: RISM's Dresden copies call the aria an insertion by an unknown composer.
  - Pokorný 400003938: the Regensburg autograph's title page and the 1782 catalogue name Eisenmann, and LaRue lists a near-identical incipit under Eisenmann.
  - Vanhal 1001356080: the W. M. G. variations.
  - Gelinek 552010264: a set credited, as alleged, to "Abate Ofelines" (1001360458) agrees beyond the theme, in Variations I, II and IV.
- **Uncertain:**
  - Guglielmi 117437: captioned with the London title of Piccinni's *Gli stravaganti*, whose printed overture has no incipit to compare.
  - Risi 400014396: the composer's identity is unsettled.
  - Venturini 840002357: a Milan ballet march, matched over 11 pitches.
  - Moscheles 450060124, Küffner 455008450 and Diabelli 450060145: arrangements of opera themes, where the match may identify the theme rather than the arranger.
- **Shared:** Henneberg 250000161.
- **Surname only:** Pfeiffer 850777458 ("Pfeiffer" only, in another hand).

**Qualification resolved:**
- Freschi 703003396: a 1682 Venetian copy names Freschi for *Olimpia vendicata*, and the Sabadini cross-reference concerns the Parma reworking.
- Fritz 806252327: the modern score was set from Fritz's printed op. 1 of 1742.

**Composer still identified, with the literature cited in the note:**
- Rosetti 1001043744: Murray A44 records the "Zobl" copy and keeps the work as Rosetti's.
- Vanhal 1001247888: Bryan D3 records a Munich copy under Haydn and keeps Vanhal.
- Handel 900001801: the overture also matches the *Rodrigo* overture in Handel's autograph, independent of the anonymous *Alchemist* adaptation.
- Scarlatti 850030784: the Paris copy was identified from the complete score of the opera.

**Other names added to notes:**
- Lampugnani on a Prague copy of the J. G. Graun symphony (400213960).
- Breitkopf's 1762 listing under Röllig for the Hasse/Röllig symphony (1001067396).

**Already identified:**
- Hasse 190011252 is named in RISM's record for the whole Stockholm volume, so it is now "already documented".
- Three are identified in print but not in RISM, and are labelled "Identified in print" (`data/literature.csv`):
  - Alberti 600236792 (Talbot 1976);
  - Gasparini 850013313 (Gasparini volume 1981, Lindgren, MGG);
  - Süßmayr 530000729 (Duda, *Nachträge und Berichtigungen*, 2012, pp. 331-332).
- Twenty more are listed in print as anonymous (Kade, Haas, Squire, Wotquenne and others), some only inferred from RISM's citations. A listing without a composer does not identify the copy, so these stay "not noted".

**Limits.** For many entries no thematic catalogue was found, exists, or could be read: 25 record none, 36 more say none was found or reachable, and others knew a catalogue only through RISM's citation. Visible only as snippets or not at all:
- LaRue;
- Rostirolla 1995;
- Bernardi 1923;
- Haberkamp 1981;
- Squire 1927;
- Biegański 1968;
- Foster/Brook for Davaux;
- Rice for Gyrowetz;
- Hochstein 2024 for Hasse;
- GraunWV;
- Springthorpe on Röllig;
- Albertyn for Farinel.

"No conflict found" means none found in what was reachable. Bernardini 1001318030 is the most likely to be identified already: RISM cites Płoski 2019, which could not be read.

## 5. Independent reviews

Codex reviewed the work twice:
- [First review](verification-2026-11-29/codex-review-pr11.md). It found the leaked worked example, sequential IDs, easy decoys and the metre giveaway, "unsure" controls counted as clean, dropped tuplets, wrong comparators in the movement pass, the Scarlatti error, and wording in ten notes.
- [Second review](verification-2026-11-29/codex-review-pr11-round2.md). It found failed pairs still counted, Henneberg's Mozart number, the W. M. G. variations, the over-read Paisiello copy, Diabelli's bass part, conflicting readings shown as clean, copy counts below what the notes cite, one number in two copies counted as two movements, decoder errors, live-check coverage, and smaller wording points.
- [Third review](verification-2026-11-29/codex-review-pr11-round3.md). It found the Ofelines variations, several catalogue records of one manuscript counted as separate copies, Weber's single-movement Concertino described as movements, the site's own renderer still replaying repeated bars wrongly, live-check gaps (Galuppi, Pichl, Asplmayr witnesses; the Wolf third-hand credit), and wording in the Henneberg, Senfft, Vanhal, Balbi, Pfeiffer, Schmidt, Vogel, Graun and Hasse notes.

Every finding was checked against the records, and each that held was fixed as described above. Further detail:
- Copy counts now read "at least N", include reviewed pairs, and count distinct manuscripts (shelfmarks), not RISM records.
- The site renders repeated bars written out, as the blind packets do.
- A replaced comparator's position and agreement are recomputed.
- The literature check now covers the 13 matches already marked composer uncertain.

## Scope

The blind re-read and the literature check cover every confirmed match not noted in RISM. The documented, probable and unresolved rows, and the anonymous concordances, keep their earlier hand review and the Codex reviews of September and October.
