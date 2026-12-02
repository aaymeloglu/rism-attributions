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
  both starts for 10 notes (or 8 covering 80% of the shorter incipit). Both copies are read with grace notes
  dropped and kept.
- **Rhythm.** Both incipits are decoded with Verovio (`notation.events`: ties merged, grace notes dropped,
  tuplets scaled, rests and whole-bar rests added to the note before, mensural values read) and the pair is
  kept only if pitch steps and duration ratios agree for 8 notes (or 6 covering 80%), so halved note values
  still agree; a duration the decoder cannot read never agrees. Verovio segfaults on some malformed incipits,
  so `notation.events_many` runs it in a worker process and a crash costs only that incipit.
- **Leads.** The local candidates are merged with RISM's own results for the source and judged by `leads.py`'s
  quick rule and full comparison. A lead is kept only when that names one composer (checked against RISM's
  dated headings, so two people of one name do not merge) and the best local copy agrees for 12 notes or more.

## Calibration

On the sources that already had a confirmed or rejected lead, leaving out the sources this round produced
leads for ([`calibrate.py`](local-search-2026-12-01/calibrate.py), [`calibration.json`](local-search-2026-12-01/calibration.json)):

- Retrieval finds the confirmed composer for 193 of 254 confirmed leads and brings back 7 of 234 rejected ones.
- The lead rule on the local candidates alone gives 231 leads: 173 name the confirmed composer, 3 a rejected
  one, 55 another composer. Scoring is by surname, so a namesake can count as the confirmed composer.

| Best local agreement | One composer named | Several named |
|---|---|---|
| 8-9 notes | 18 of 23 confirmed | 1 of 14 |
| 10-11 notes | 39 of 46 | 1 of 14 |
| 12-13 notes | 31 of 33 | 5 of 14 |
| 14 or more | 68 of 73 | 10 of 14 |

The cut (12 or more notes, one composer) keeps 99 of 106 there.

## Funnel

| | Symphonies | Concertos | Operas | Overtures | All |
|---|---|---|---|---|---|
| Anonymous sources without a lead | 720 | 792 | 1,506 | 263 | 3,281 |
| With local candidates | 150 | 194 | 293 | 38 | 675 |
| Leads after the cut | 12 | 16 | 33 | 4 | 65 |

The first row counts a source once per genre it is searched in (3,240 distinct sources). For 14 of the 65,
RISM's own search had returned candidates that made no lead; the local search added copies that did.

## Review

Hand review ([`verdicts.py`](local-search-2026-12-01/verdicts.py)): 43 confirmed, 6 probable, 3 unresolved,
13 rejected. The same music in 49 of 65 leads (75%), below the 93% of the calibration: those sources were
ones where RISM's own search had already produced a lead, and these were the ones where it had not.

- **Rejected (13).** A scale, a broken chord, an octave figure or a one-bar motif, mostly against a different
  kind of piece (a cantata, organ versets, an aria's continuo) or another movement in another metre.
- **Probable (6).** Short or partial agreement: Cambini (held notes and one repeated bar), a Lortzing battle
  overture (one bar and half its repeat, with the same title and library), Habermann (a contrafactum), Vinci's
  sinfonia as a motet's introduction, a Grétry march quoted in Les Étrennes, a Jommelli concerto Largo that is
  a number from Sofonisba.
- **Unresolved (3).** Vallotti (a common sequence), Kunzen (a broken-chord motif shifted by half a bar),
  Andreozzi (the same declamation under different words).
- **What it found.** Mostly operatic: arias identified from excerpts and contrafacta (Hasse's Il trionfo di
  Clelia, Galuppi, Winter's Das unterbrochene Opferfest, Abos, Bertoni, Sartorio, Varischino, Freschi,
  Pollarolo, Terradellas), parody airs (Mondonville, Ninette à la cour), overtures (Boieldieu's Le Calife de
  Bagdad twice, Jommelli's Caio Mario) and instrumental works (a Michael Haydn symphony, a Suhl concerto in all
  three movements, Pleyel, Valentine, Cramer's clarinet concertino). Fischer's minuet turns up as an aria
  ascribed to "Venturino".

## Code review

A Codex review of the first version found, among other things, that mensural note values decoded as zero and
passed the rhythm check as wildcards, that grouping composers without dates could merge two people of one
name, and that a longer agreement later in an incipit could hide one at the opening
([`codex-review.md`](local-search-2026-12-01/codex-review.md)). After the fixes four leads dropped out (all had
been rejected) and eleven came in (reviewed above). One finding is left as it is: `pae.expand_repeats` replays a
repeated bar at the octave in force at the end of the bar before, as Verovio does, so a written-out copy can
differ by an octave there.

## Blind re-read

[`blind/`](local-search-2026-12-01/blind) and [`blind2/`](local-search-2026-12-01/blind2): 31 test items,
6 controls, 8 movement probes. Every test item was read "same" for the expected copy; in 7 the reader also
called a decoy the same, and each decoy shares the music: a Carulli rondo on the Rossini tune, a compilation
with it, Genast's insertion aria for the Calife (which its record says draws on the overture), a contrafactum
of the Abos aria under Manna that RISM marks misattributed, and the Fischer minuet in quartets under Davaux, a
keyboard piece under Holzmann and a trio naming Fischer. No control was called the same. Two of the eight
movement probes (Pleyel) were read the same. In the Auletta aria only the violin pair was read the same, and
the note cites only that.

## Literature check

[`literature/`](local-search-2026-12-01/literature) and [`literature2/`](local-search-2026-12-01/literature2):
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
- **Confirmed as stated:** Tarchi's Giulio Sabino (Turin 1790); Lortzing's battle overture for Graf Benjowski (an
  autograph, not in LoWV); Valentine's set is YouV 22.

No anonymous copy was found already attributed in print. The Cambini copy is listed without a composer in
Squire's catalogue of the King's Music Library, and possibly an earlier Dauvergne match in Maillard (1999), where
the snippet is unclear.
