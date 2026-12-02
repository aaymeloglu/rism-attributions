# Local search of RISM's export, 1 December 2026

RISM's own incipit search (`tools/discover.py`) compares the first three bars of each movement in the same
key and metre, and drops an opening with more than 40 hits. `tools/local_search.py` searches RISM's monthly
export instead (`source-latest.xml.gz`, CC BY, parsed by `tools/rism_export.py`) without those limits, for the
anonymous sources that had no lead from the other three conditions.

## Method

- **Retrieval.** Windows of eight notes (repeats collapsed) at the opening of each incipit, compared as staff
  positions: letter steps with accidentals ignored, so a copy in any key or metre is found. Either incipit may
  start up to two notes later (a pickup, or a part entering after rests). Windows that are a plain scale run,
  one leap size throughout, a repeated two-interval pattern, or mostly broken-chord figuration are skipped.
- **Pitch.** A retrieved pair is kept if the pitch intervals, key signatures applied, agree from at or near
  both starts for 10 notes (or 8 covering 80% of the shorter incipit). Both copies are read, for retrieval and
  for this check, with grace notes dropped and kept.
- **Rhythm.** Both incipits are decoded with Verovio (`notation.events`: ties merged, grace notes dropped,
  tuplets scaled, rests and whole-bar rests added to the note before, metre changes followed) and the pair is
  kept only if pitch steps and duration ratios agree for 8 notes (or 6 covering 80%), so halved note values
  still agree. A duration the decoder cannot read (mensural values, whose ratios depend on the mensuration)
  never agrees, even when a rest follows it. Verovio segfaults on some malformed incipits,
  so `notation.events_many` runs it in a worker process and a crash costs only that incipit.
- **Leads.** The local candidates are merged with RISM's own results for the source and judged by `leads.py`'s
  quick rule and full comparison. A lead is kept only when that names one composer (checked against RISM's
  person ids, so two people of one name do not merge) and the best local copy agrees for 12 notes or more.

## Calibration

On the sources that already had a confirmed or rejected lead from the other conditions (RISM's search or
LaRue), leaving out the sources this round produced leads for ([`calibrate.py`](local-search-2026-12-01/calibrate.py), [`calibration.json`](local-search-2026-12-01/calibration.json)):

- Retrieval finds the confirmed composer for 197 of 254 confirmed leads and brings back 7 of 234 rejected ones.
- The lead rule on the local candidates alone gives 240 leads: 178 name the confirmed composer, 3 a rejected
  one, 59 another composer. Scoring is by surname, so a namesake can count as the confirmed composer.

| Best local agreement | One composer named | Several named |
|---|---|---|
| 8-9 notes | 19 of 26 confirmed | 1 of 16 |
| 10-11 notes | 38 of 45 | 1 of 14 |
| 12-13 notes | 29 of 31 | 6 of 15 |
| 14 or more | 73 of 78 | 11 of 15 |

The cut (12 or more notes, one composer) keeps 102 of 109 there.

## Funnel

| | Symphonies | Concertos | Operas | Overtures | All |
|---|---|---|---|---|---|
| Anonymous sources without a lead | 720 | 792 | 1,506 | 263 | 3,281 |
| With local candidates | 151 | 195 | 299 | 38 | 683 |
| Leads after the cut | 12 | 17 | 34 | 4 | 67 |

The first row counts a source once per genre it is searched in (3,240 distinct sources). For 14 of the 67,
RISM's own search had returned candidates that made no lead: in 11 the local search added copies RISM had not
returned, and in 3 (Suhl, Pleyel, the Maître de musique) it added matching incipits on copies it had.

## Review

Hand review ([`verdicts.py`](local-search-2026-12-01/verdicts.py)): 44 confirmed, 6 probable, 3 unresolved,
14 rejected. The same music in 50 of 67 leads (75%), below the 94% of the calibration: those sources were
ones where the other conditions had already produced a lead, and these were the ones where they had not.

- **Rejected (13).** A scale, a broken chord, an octave figure or a one-bar motif, mostly against a different
  kind of piece (a cantata, a motet, organ versets, an aria's continuo) or another movement in another metre.
- **Probable (6).** Short or partial agreement: Cambini (held notes and one repeated bar), a Lortzing battle
  overture (one bar and half its repeat, with the same title and library), Habermann (a contrafactum), Vinci's
  sinfonia as a motet's introduction, a Grétry march quoted in Les Étrennes, a Jommelli concerto Largo that is
  a number from Sofonisba.
- **Unresolved (3).** Vallotti (a common sequence), Kunzen (a broken-chord motif shifted by half a bar),
  Andreozzi (the same declamation under different words).
- **What it found.** Mostly operatic: arias identified from excerpts and contrafacta (Hasse's Il trionfo di
  Clelia, Galuppi, Winter's Das unterbrochene Opferfest, Abos, Bertoni, Sartorio, Varischino, Freschi,
  Pollarolo, Terradellas, Borghi), parody airs (Mondonville, Ninette à la cour), overtures (Boieldieu's Le Calife de
  Bagdad twice, Jommelli's Caio Mario) and instrumental works (a Michael Haydn symphony, a Suhl concerto in all
  three movements, Pleyel, Valentine, Cramer's clarinet concertino). Fischer's minuet turns up as an aria
  ascribed to "Venturino".

## Code review

Two Codex reviews ([`codex-review.md`](local-search-2026-12-01/codex-review.md),
[`codex-review-2.md`](local-search-2026-12-01/codex-review-2.md)) found, among other things, that mensural note
values passed the rhythm check as wildcards, that grouping composers without dates (and then by dated heading)
could merge two people of one name, that a longer agreement later in an incipit could hide one at the opening,
that grace notes were read on one side only, and that whole-bar rests and metre changes were miscounted. After
the fixes four leads dropped out (all had been rejected) and thirteen came in (reviewed above). Two findings are
left as they are, both costing recall or noted in a verdict rather than adding false leads:

- A measure repeat after an octave change reads differently in the pitch stage (`pae`) and the rhythm stage
  (Verovio, through `pae.expand_repeats`), so such a pair can fail the rhythm check.
- The quick rule can count one tune twice when a copy encodes it in two parts (keyboard and voice), so a shared
  opening can pass as one composer's; for the Fischer minuet the full comparison would have tied, and the
  verdict records the dispute.

## Blind re-read

[`blind/`](local-search-2026-12-01/blind), [`blind2/`](local-search-2026-12-01/blind2) and
[`blind3/`](local-search-2026-12-01/blind3): 32 test items, 8 controls, 8 movement probes. Every test item was
read "same" for the expected copy; in 7 the reader also
called a decoy the same, and each decoy shares the music: a Carulli rondo on the Rossini tune, a compilation
with it, Genast's insertion aria for the Calife (which its record says draws on the overture), a contrafactum
of the Abos aria under Manna that RISM marks misattributed, and the Fischer minuet in quartets under Davaux, a
keyboard piece under Holzmann and a trio naming Fischer. No control was called the same (one drew an "unsure"). Two of the eight
movement probes (Pleyel) were read the same. In the Auletta aria only the violin pair was read the same, and
the note cites only that.

## Literature check

[`literature/`](local-search-2026-12-01/literature), [`literature2/`](local-search-2026-12-01/literature2) and
[`literature3/`](local-search-2026-12-01/literature3):
this round's confirmed matches not noted in RISM, and three earlier ones not yet checked (840002821, 500230659,
850609534). Findings applied to the notes:

- **Auletta.** "Ha un gusto da stordire" is Lauretta's aria in Act I, scene 1 of Auletta's Orazio. Older catalogues
  give it to Pergolesi with the Paris Il maestro di musica; Walker (1952) assigns it to Auletta, followed by Zedler
  and others (2023).
- **Duni.** "Fillettes folettes" is ariette no. 2 of Favart's Ninette à la cour (1755), a pasticcio of Italian
  ariettes that Duni at most arranged (Sonneck 1921). The match names the number, not its composer (work-only).
- **Michael Haydn.** The Sondershausen symphony is his Symphony no. 27 (MH 358, Perger 18, 1784); Hoboken listed it
  as I:B-flat1 among works attributed to Joseph.
- **Freschi.** His Olimpia vendicata is dated 1681 or 1682 (the libretto says 1682); Scarlatti's setting was given
  in Naples in December 1685, and the aria's text is in both librettos.
- **Mondonville.** Le Trompeur trompé is Vadé's opéra comique (Foire Saint-Germain, 1754); its printed libretto appears
  to name "Du Dieu des coeurs" as the tune of this air.
- **Borghi.** Nicomede is Giuseppe Giordani's (Genoa 1790, with Rubinelli); the Milan copy of the aria names
  Borghi and says Rubinelli sang it, so it may have travelled with him, and whose it is stays open (disputed).
- **Confirmed as stated:** Tarchi's Giulio Sabino (Turin 1790); Lortzing's battle overture for Graf Benjowski (an
  autograph, not in LoWV); Valentine's set is YouV 22; Pollarolo's Il Roderico (1684; Gasparini's Roderico of 1694
  is a separate setting).

No anonymous copy was found already attributed in print. The Cambini copy is listed without a composer in
Squire's catalogue of the King's Music Library, the Mondonville air in Emerson's catalogue of the Berkeley vocal
manuscripts (no. 618, item 223), and possibly an earlier Dauvergne match in Maillard (1999), where
the snippet is unclear.
