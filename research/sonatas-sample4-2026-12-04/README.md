# Sonatas, fourth sample, 4 December 2026

200 more anonymous sonatas, drawn at random (seed 20261204) from the 2,712 that the first three samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md); seed 202612033,
[sonatas-sample3-2026-12-03](../sonatas-sample3-2026-12-03/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits. `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 700; the other 2,512 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then the same review as the third
sample: hand verdicts (`verdicts.py`), a blind re-read, a literature check and an independent review by Codex.

The rerun leaves the leads of the first 500 sources unchanged, and `runs/sonatas/local.json` is unchanged: the
local export search found no lead in this sample that the other rules had not.

| Stage | Sources |
|---|---|
| Sampled | 200 |
| At least one other-source candidate kept after RISM's incipit search and filtering | 80 |
| Shared opening among several composers (tie, no lead) | 27 |
| Leads | 36 leads on 34 sources (32 quick rule, 4 full comparison, 0 local search) |

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 450030110 | Pleyel | quick | confirmed | 'Sonata II' for piano four hands is the first movement of the quintet BenP 273, 18 notes, eight attributed copies |
| 702000451 | Chiabrano | quick | confirmed | the Allegro against 'Sonata 5' 'Del Signore Chabran' in another Brussels manuscript; the third movements are both rondeaux |
| 704002071 | Mascitti | quick | confirmed | 'Sonata sexta' against the Harvard 'Sonata Decima Terza Di Michele', 13 notes; Harvard encodes only the Adagio |
| 850613683 | Lorenzo de Rossi | quick | confirmed | a Vatican harpsichord sonata against 'Sonata p[er] Cimbalo dell'Abb[at]e de Rossi' (Brussels) |
| 850624601 | Benedetto Marcello | quick | confirmed | an incomplete organ piece is the Presto of the harpsichord sonata SelM C736a (Salzburg) |
| 852034216 | Vento | quick | confirmed | the third of six Montecassino sonatas, against three attributed copies (Los Angeles, two at Montecassino) |
| 137868 | Valentini | quick | confirmed | a cello 'airia' is the Allegro of op. 8 no. 4, 'Allettamento Quarto' (1714), a ninth lower |
| 702000704 | Corelli | quick | confirmed | 'Sonata Secunda' of a Leuven set of twelve, organ bass only, against the bass of op. 2 no. 2 (MarC 2.2) |
| 469409518 | Tartini | quick | confirmed, uncertain | against 'Duetto III' for two violas in the Sing-Akademie, which RISM gives to Tartini as alleged |
| 851002425 | Cattenacci | quick | confirmed | an organ piece against the fourth of six Montecassino 'Sonate d'Organo per l'Offertorio' by Cattenacci |
| 850684964 | Pleyel | full comparison | confirmed, uncertain | the Rondeau of the quartet BenP 332, 28 attributed sources; one Warsaw copy qualifies Pleyel as alleged |
| 1001069600 | Pleyel | quick | confirmed, work-only, already documented | the theme of variations; the anonymous record already names Pleyel for the theme |
| 212001926 | Leclair | quick | confirmed, already documented | the second movement, which the record's 2019 note already gives to Leclair (op. 1 no. 7); the rest anonymous |
| 450031917 | Lapis | quick | confirmed, already documented | the Munich copy's record already cites this source |
| 700008505 | Lapis | quick | confirmed, already documented | both Beuerberg records already cite this source |
| 469223300 | Hasse | quick | confirmed, uncertain, already documented | the record already names Hasse's sonata as the basis; one comparator is conjectural |
| 250000622 | Asplmayr | quick | probable | one movement of seven against an Asplmayr ballet sinfonia (Hamburg) |
| 850711545 | Paisiello | quick | probable | the sinfonia of I giuochi d'Agrigento (RobP 1.84), eight copies; a stock fanfare opening |
| 850022612 | Naumann | quick | probable | the sinfonia of Elisa, four copies; a common broken-triad opening |
| 852035218 | Koželuh | full comparison | probable | the bass of 'Rondò. Poco adagio' against the violone of the concerto PosK IV:11's rondo, same heading |
| 112874 | Pleyel | full comparison | probable | the tune of no. 4 of Bisch's Harmonie arrangements of Pleyel (André); the work is not named |
| 451509488 | Daniel Purcell | quick | unresolved, uncertain | a bass line in 3/2 against a London sonata bass under 'Purcell'; the first bar differs |
| 851003021 | Naumann | quick | unresolved, uncertain | a falling turn sequence at another pace than Naumann's motet |
| 851002919 | Colla | quick | unresolved, name-only | a stock figure for full organ, under an unidentified 'Colla' |
| 12 others | Festa, Kalliwoda, Lasso, Jomelli, Giordani, Cianchettini, Strauß, Singer, Kindermann, Bamberg, Ferrari, Pittrich | | rejected | offset contours, other metres or note values, a bass against a voice, a shared French tune (Kindermann) |

Ferrari is the fourth full-comparison lead.

So 9 of the 200 are new identifications with the composer identified (Pleyel, Chiabrano, Mascitti, Lorenzo de
Rossi, Benedetto Marcello, Vento, Valentini, Corelli, Cattenacci), and two more with the composer uncertain (Tartini,
Pleyel). Five are already documented in RISM. Five more are probable, among them a movement of a probable compilation
(Asplmayr) and two opera sinfonias in keyboard or violin copies (Paisiello, Naumann).

One new anonymous concordance was compared by eye: a duet for two oboes in C and one for two flutes in F in the same
Poreč collection agree in all three encoded movements, a fourth apart.

## Blind re-read

[`blind/`](blind), built with `--new --controls 4 --review blind-2026-12-04 --seed 20261204 --batches 7` (17 items
fill six batches): 11 test items, 2 movement items and 4 controls, each batch read by a separate Claude session with
no tools that saw only `prompts/blind-reader.md` and its batch.

- All 11 test pairs were read "same". For Pleyel's rondo (850684964) the reader also called all three decoys the
  same: they are copies of the same rondo, BenP 332/3, in two Wrocław keyboard sonatas under Pleyel (BenP 515/1) and
  a Leipzig ballet pasticcio, which the search had ranked as rivals. That note is now in the verdict.
- Both movement items (Mascitti's allemanda and corrente, each set against the Harvard Adagio, the only movement
  that record encodes) were scored "different". For the corrente the reader instead called a decoy the same, a
  Larghetto from an opera excerpt in Stockholm (RISM 190009493) whose voice has the corrente's pitches with other
  note values: a reading by pitch alone, of a figure common enough to be shared by chance.
- All 4 controls were "none".

`blind.py csv` over the earlier rounds alone, in the order of BLIND_ROUNDS in `tests/test_data.py`, reproduces
`data/reviewed_incipits.csv` byte for byte; adding this round adds 11 rows and changes none.

## Literature check

[`literature/`](literature), merged in `literature-check.json`: the 11 entries confirmed without an earlier note in
RISM, in four groups. No entry has a conflicting attribution in what was reached, and no anonymous copy is
identified in print.

- Cattenacci: the reference works reached (Enciclopedia della musica 1972, Radole 2005, Galli 1891) make him a
  Milanese Observant Franciscan who published Sonate d'organo with Giussani in 1791-1792 and died about 1800 (one
  source says 1786). RISM's '1800c+' is that death date, so the 1750-1799 dating of the anonymous copy fits; the
  verdict, first written as uncertain on a supposed date conflict, is now secure.
- Tartini: the duet rests on one title page, which RISM qualifies as alleged; the online Tartini catalogue includes
  another duet from the same Berlin set (Duetto V, matched to an autograph) but not Duetto III. That is an omission,
  not a rejection; the attribution stays uncertain.
- Chiabrano and Lorenzo de Rossi: the attributed copies say only 'Chabran' and 'Abbate de Rossi', and the
  identification of the person is RISM's (Newman calls Lorenzo de Rossi the very likely composer). Which Chiabrano
  brother published the violin sonatas as Chabran's is not settled in the snippets reached.
- Mascitti: the Harvard comparator is headed only 'Di Michele' and RISM's Mascitti there is ascertained; Dean's
  study (1971) was not reachable.
- Corelli: op. 2 no. 2 is MarC 2.2. The Leuven part comes from the Di Martinelli collection, whose catalogue
  (Schreurs, 2000) was not reachable.
- Valentini: op. 8 no. 4 in B major (Rome, 1714). The Greensboro manuscript has a modern edition of anonymous cello
  sonatas (IMSLP, 2021) whose contents could not be checked; if it includes this movement, it prints it as
  anonymous.
- Pleyel, Benedetto Marcello and Vento: Benton, Selfridge-Field and no catalogue (Vento) respectively; nothing
  found against the attributions. An Anuario musical article (2012) appears to identify another anonymous keyboard
  sonatina, in Zaragoza, as BenP 332/3.

## Codex review

CODEX
