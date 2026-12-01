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
  both starts for 10 notes (or 8 covering 80% of the shorter incipit).
- **Rhythm.** Both incipits are decoded with Verovio (`notation.events`: ties merged, grace notes dropped,
  tuplets scaled, rests added to the note before) and the pair is kept only if pitch steps and duration ratios
  agree for 8 notes (or 6 covering 80%), so halved note values still agree. Verovio segfaults on some malformed
  incipits, so `notation.events_many` runs it in a worker process and a crash costs only that incipit; one of the
  6,158 anonymous incipits decodes to no notes.
- **Leads.** The local candidates are merged with RISM's own results for the source and judged by `leads.py`'s
  quick rule and full comparison. A lead is kept only when that names one composer and the best local copy
  agrees for 12 notes or more.

## Calibration

On the sources that already had a confirmed or rejected lead, with RISM's own candidates left out
([`calibrate.py`](local-search-2026-12-01/calibrate.py), [`calibration.json`](local-search-2026-12-01/calibration.json)):

- Retrieval finds the confirmed composer for 194 of 254 confirmed leads and brings back 6 of 234 rejected ones.
  Without the rhythm check it found 221 and brought back 81.
- The lead rule on the local candidates alone gives 254 leads: 168 name the confirmed composer, 3 a rejected
  one, 83 another composer.

| Best local agreement | One composer named | Several named |
|---|---|---|
| 8-9 notes | 20 of 38 confirmed | 1 of 22 |
| 10-11 notes | 37 of 43 | 2 of 24 |
| 12-13 notes | 27 of 28 | 4 of 15 |
| 14 or more | 65 of 68 | 12 of 16 |

The cut (12 or more notes, one composer) keeps 92 of 96 there.

## Funnel

| | Symphonies | Concertos | Operas | Overtures | All |
|---|---|---|---|---|---|
| Anonymous sources without a lead | 720 | 792 | 1,506 | 263 | 3,281 |
| With local candidates | 197 | 261 | 378 | 56 | 892 |
| Leads after the cut | 13 | 13 | 27 | 5 | 58 |

## Review

Hand review ([`verdicts.py`](local-search-2026-12-01/verdicts.py)): 39 confirmed, 3 probable, 3 unresolved,
13 rejected. The same music in 42 of 58 leads (72%), below the 96% of the calibration: the calibration
sources were ones RISM's own search had already found something for, and these were not.

- **Rejected (13).** A scale, a broken chord, an octave figure or a horn call, mostly against a different kind
  of piece (a chorale, organ versets, a mass, an aria's continuo) or another movement in another metre. One
  was the Andante of Haydn's Symphony Hob. I:94 against Handel.
- **Unresolved (3).** Vallotti (a common sequence), Kunzen (a broken-chord motif shifted by half a bar),
  Andreozzi (the same declamation under different words).
- **What it found.** Mostly operatic: arias identified from excerpts and contrafacta (Hasse's Il trionfo di
  Clelia, Galuppi, Winter's Das unterbrochene Opferfest, Abos, Bertoni, Sartorio, Varischino, Freschi), overtures
  (Boieldieu's Le Calife de Bagdad twice, Jommelli's Caio Mario, a Lortzing entr'acte), and instrumental works
  (a Michael Haydn symphony, a Suhl concerto in all three movements, Pleyel, Cambini,
  Valentine, Cramer's clarinet concertino). Fischer's minuet turns up as an aria ascribed to "Venturino".

## Blind re-read

[`blind/`](local-search-2026-12-01/blind): 29 test items, 4 controls, 7 movement probes. Every test item was
read "same" for the expected copy; in 7 the reader also called a decoy the same, and each decoy is another copy
of the same music (a Carulli rondo on the Rossini tune, Genast's insertion aria for the Calife, a contrafactum
of the Abos aria under Manna that RISM marks misattributed, and the Fischer minuet in quartets under Davaux, a
keyboard piece under Holzmann and a trio naming Fischer). No control was called the same. Two of the seven
movement probes (Pleyel) were read the same.

## Literature check

[`literature/`](local-search-2026-12-01/literature): 28 entries (this round's confirmed matches not noted in RISM,
and two earlier ones not yet checked). Findings applied to the notes:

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

No anonymous copy was found already attributed in print. Two are listed without a composer: the Cambini copy in
Squire's catalogue of the King's Music Library, and possibly an earlier Dauvergne match in Maillard (1999), where the snippet is unclear.
