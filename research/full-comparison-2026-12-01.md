# Full comparison in concertos, operas and overtures, 1 December 2026

The full comparison was first tried on symphonies ([rivals-2026-12-01.md](rivals-2026-12-01.md)) as a
"second pass" switched on per genre. It is now part of the one lead rule, run for every genre (METHOD.md,
step 2). This round reviews what it adds to concertos, operas and overtures.

## What it added

Existing leads are unchanged. The full comparison added 48 leads on 46 sources: 7 in concertos, 39 in operas
(37 sources) and 2 in overtures. Two opera sources have a winner and rivals with counted incipits (Vinci
112562, with Farinelli and Scheicher). Every other source is one where a single composer's copy matched among
several hits.

Across the four genres, the full comparison found a winner in 3 of the 727 sources whose opening several named
composers share, and in 60 of the 69 sources where only one composer was named.

## Verdicts

Hand review, rhythm included:

| | Leads |
|---|---|
| Same music, composer identified, not noted in RISM | 8: Lang 500028014, Lully 704001070, Leo 1001363614, Grétry 150203646, Sarti 240007038, Baumbach 455027633, Baudron 702020077, Rameau 840002797 |
| Same music, composer uncertain, not noted in RISM | 6: Hasse 250006372, 220015565, 220015642 (one march, see below), Porta 456011368, Champein 600258865, La Borde 600258876 |
| Same music, already documented | 14 |
| Probable | 2: Malzat 456007461, Favart 704003679 |
| Unresolved | 1: Rutini 600258863 |
| Rejected | 17 |

Points of interest:
- **The Elephanten-Marsch.** Four anonymous copies carry one tune:
  - two keyboard marches at Herrnhut (220015565, 220015642);
  - a march at Leipzig (225003979), whose record already names Hasse as doubtful;
  - the opening Allegro maestoso of a D-major concerto at Weimar (250006372).
  
  The tune is the "Elephanten-Marsch" of D-B Mus.ms. 30327 (64), which RISM ascribes to Hasse
  conjecturally. Another copy, D-ALTbethmannhollweg (452511831), is captioned "Elephanten March. Dell Sigr
  Hasse". The Leipzig record notes the march is not in Hasse's *Solimano* (Dresden 1753). The attribution
  stays uncertain.
- **Already documented** covers several kinds of prior record:
  - Titles that already name the work: Grétry's *Théodore et Paulin*, Ziani's *Candaule*, Varischino's
    *L'Odoacre* ×2, Vinci's *Eraclea*.
  - Records that already name the composer or carry a catalogue number:
    - Blavet's *Le Jaloux corrigé*: Stieger lists two operas of the title, and the match shows this
      copy is Blavet's.
    - Gluck: GluckWV-online 3.1.1.1, in two copies.
    - Weber: J 277.
    - Sacchini or Traetta: the record proposes both.
    - Hasse.
    - Adam's *Régine* quadrille.
  - Another source's record that already cites this copy:
    - Vinci's "Non so se sdegno amor".
    - Orlandini: the Rostock record cites the Dresden manuscript Mus.2666-K-1 for a different aria. By
      the repository's rule, shelfmarks are counted, not records.
- **Arrangements and parodies** identify the tune, not the arranger:
  - Adam's *Régine* quadrille is marked "work only".
  - The *Pétrine* air is probably Lully's tune under Favart's parody words, so it is probable.
  - Vadé's air is a vaudeville timbre ("Des Sabotiers italiens") and was rejected: a timbre names no composer.

## Blind re-read

The 14 new same-music matches were re-read blind: 16 test items, 2 movement items and 4 controls, read by
three fresh reviewers given only `prompts/blind-reader.md` and their batch (archived in
[`full-comparison-2026-12-01/blind/`](full-comparison-2026-12-01/blind/)).
- **Tests:** 15 of the 16 picked the matched copy.
  - The exception is Baumbach's violin incipit, judged unsure because the violin's ritornello leaves
    the voice after two bars. Baumbach's voice incipit was the same in 22 notes, so the match counts 1 of 2.
- **Controls:** none drew a "same".
- **Movement items:** neither of the Hasse concerto's two other incipits matched.
- **Rivals also called the same:** in ten tests the reviewer also called a rival the same. Each was checked:
  every one is another copy of the same music.
  - Anonymous copies of the same airs and marches; Rameau, Champein, Grétry, Porta, Leo and Baudron each
    have one or more.
  - A compilation of the same *Temple de la Paix* suite.
  - The second Elephanten-Marsch copy headed Hasse.

## Literature

LITERATURE

## Follow-ups

- The catalogue-number check (`CATNO` in `tools/leads.py`) does not recognise "GluckWV". The two Gluck copies
  were caught by the names-composer test instead.
- Anonymous copies the blind readers found to be the same music are further copies of these identifications.
  They are not added here.
