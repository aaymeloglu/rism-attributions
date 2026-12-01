# Full comparison in concertos, operas and overtures, 1 December 2026

The full comparison was first tried on symphonies ([rivals-2026-12-01.md](rivals-2026-12-01.md)) as a
"second pass" switched on per genre. It is now part of the one lead rule, run for every genre (METHOD.md,
step 2). This round reviews what it adds to concertos, operas and overtures.

## What it added

Existing leads are unchanged. The full comparison added 48 leads on 46 sources: 7 in concertos, 39 in operas
(37 sources) and 2 in overtures.
- **Rival leads:** one opera source produced rival leads, Vinci 112562, whose rivals Farinelli and Scheicher
  had counted incipits.
- **Uncounted rivals:** Sacchini 250012025 beat two rivals whose incipits did not count.
- **Everything else:** single-composer sources, where one composer's copies matched among several hits.

Across the four genres the full comparison found a winner in 3 of the 727 sources whose opening several named
composers share (716 distinct RISM records, since some sources were searched in two genres), and in 60 of
the 69 sources where only one composer was named.

## Verdicts

Hand review, rhythm included, after an independent review (below):

| | Leads |
|---|---|
| Same music, composer identified, not noted in RISM | 10: Lang 500028014, Lully 704001070, Sarti 240007038, Baumbach 455027633, Porta 456011368, Rameau 840002797, Ziani 703003429, Vinci 852032643, Varischino 850013529 and 850013825 |
| Same music, composer uncertain, not noted in RISM | 7: Grétry 150203646, Hasse 220015565 and 220015642 (one march, see below), Leo 1001363614, Champein 600258865, Propiac 600258876 (RISM heading La Borde), Baudron 702020077 (or Beaumarchais) |
| Same music, already documented | 10 |
| Probable | 4: Hasse 250006372 (a concerto opening on the march tune), Malzat 456007461, Vadé 190026974 (a vaudeville timbre), Favart 704003679 |
| Unresolved | 2: Michele 212008719, Rutini 600258863 |
| Rejected | 15 |

Points of interest:
- **The Elephanten-Marsch.** Four anonymous copies carry one tune:
  - two keyboard marches at Herrnhut (220015565, 220015642);
  - a march at Leipzig (225003979), whose record already names Hasse as doubtful;
  - the opening Allegro maestoso of a D-major concerto at Weimar (250006372), which borrows the tune and so
    says nothing about the concerto's composer (probable).

  The tune is the "Elephanten-Marsch" of D-B Mus.ms. 30327 (64), which RISM ascribes to Hasse
  conjecturally. Another copy, D-ALTbethmannhollweg (452511831), is captioned "Elephanten March. Dell Sigr
  Hasse". The Leipzig record notes the march is not in Hasse's *Solimano* (Dresden 1753), and the RISM
  incipits of *Solimano*'s score copies bear that out: their Marcia is a different tune. No printed source
  naming the march's composer was found, so the attribution stays uncertain.
- **Grétry's march.** It matches the Prague excerpts from *La Rosière de Salency* (1773), but RISM 702003337,
  a "Contredanse de La Rosière" at Brussels with the same tune, carries the caption date "6 8bre 62". That is
  most likely 6 October 1762. A pasticcio *La Rosière de Salency* by Blaise, Duni, Monsigny and others also
  came earlier. The tune may not be Grétry's.
- **Libretti set by more than one composer.** The anonymous titles name *Candaule*, *Eraclea* and
  *L'Odoacre*, but other composers set or revised them: Sarro's *Candaule* (Naples 1706), Alessandro
  Scarlatti's *Eraclea* (Naples 1700), and Scarlatti's additions to the Naples *Odoacre* (1694). So the match
  is what shows whose setting each copy preserves, and these count as new, with the composer named in the note.
- **Already documented** (10):
  - Records that name the work and composer, or carry a catalogue number:
    - Grétry's *Théodore et Paulin* (the title guesses "Théodore?").
    - Blavet's *Le Jaloux corrigé*: Stieger lists two operas of that title, and the match shows this copy
      is Blavet's.
    - Gluck: GluckWV-online 3.1.1.1, in two copies.
    - Weber: J 277, whose waltz arranger is unknown.
    - Sacchini or Traetta: the record proposes both.
    - Hasse.
    - Adam's *Régine* quadrille.
  - Another source's record that already cites this copy:
    - Vinci's "Non so se sdegno amor".
    - Orlandini: the Rostock record cites the Dresden manuscript Mus.2666-K-1 for aria No. 5, while this
      match is a different aria (No. 3). By the repository's rule, shelfmarks are counted, not records, so it
      counts as documented, although the aria-level concordance is new.
- **Arrangements, parodies and timbres** identify the tune, not the arranger:
  - Adam's *Régine* quadrille, marked "work only".
  - Weber's Freischütz waltzes, marked "work only".
  - The *Pétrine* air (probable). Its words and tune appear among Rebel and Francœur's pieces for the 1758
    revival of Lully's *Proserpine* (BnF, "Recueil de simphonies"), so it is probably that revival's tune,
    not Lully's.
  - Vadé's air, sung to the vaudeville timbre "Des Sabotiers italiens" (probable, work only).

## Blind re-read

The 14 matches first judged same music and not noted in RISM were re-read blind: 16 test items, 2 movement items and 4 controls, read by
three fresh reviewers given only `prompts/blind-reader.md` and their batch (archived in
[`full-comparison-2026-12-01/blind/`](full-comparison-2026-12-01/blind/)).
- **Tests:** 15 of the 16 picked the matched copy.
  - The exception is Baumbach's violin incipit, judged unsure because the violin's ritornello leaves
    the voice after two bars. Baumbach's voice incipit was the same in 22 notes, so the match counts 1 of 2.
- **Controls:** none drew a "same".
- **Movement items:** neither of the Hasse concerto's two other incipits matched.
- **Gap:** the Rameau copy's other incipit, the Chœur "Est-il sans aimer" (1.1.1), was not read blind.
  `blind.py` skips an uncounted incipit when its best agreement with the composer's copies is under three
  pitches. It is the *Proserpine* tune, not Rameau's.
- **Rivals also called the same:** in ten tests the reviewer also called a rival the same. Each was checked:
  every one is another copy of the same music.
  - Anonymous copies of the same airs and marches; Rameau, Champein, Grétry, Porta, Leo and Baudron each
    have one or more. For Grétry, one of them is the 1762 Brussels contredanse discussed above.
  - A compilation of the same *Temple de la Paix* suite.
  - The second Elephanten-Marsch copy headed Hasse.

## Literature

Two research agents checked the 14 matches against catalogues, Google Books, Internet Archive full text and
library catalogues ([`full-comparison-2026-12-01/literature-check.json`](full-comparison-2026-12-01/literature-check.json)).
Every finding below was checked against the RISM records or the cited source before use.
- **Propiac, not La Borde.** The matched arrangement's text incipit, "Thétis par Jupiter dès longtemps
  cajolée", is Iris's air in the 1788 *Les Trois déesses rivales* by Piis with music by Propiac (Grimm,
  *Correspondance littéraire*; Propiac's printed score). RISM's heading, conjecturally La Borde, confuses it
  with La Borde's unperformed piece of the same title. The identity is now Propiac and the attribution
  uncertain, since the melody has not been compared with Propiac's score.
- **Baudron or Beaumarchais.** "Cœurs sensibles, cœurs fidèles" is the closing vaudeville of *Le Mariage de
  Figaro*. The Almanach musical (1858) says Beaumarchais wrote this tune himself and Baudron the rest of the
  music. Constant Pierre (1904) leaves it between the two ("dit-on"). So the attribution is disputed.
- **Leo.** *S. Elena al Calvario* is securely Leo's, but the matched textless Aria stands before "Parte
  Prima" in the Bologna violin part. None of the 32 encoded incipits of the Dresden score (RISM 212006053)
  is like it, so the aria may not belong to the oratorio. The attribution is uncertain.
- **Hasse.** See above: not *Solimano*'s march, and only a manuscript heading names Hasse.
- **Porta.** "Pensa a serbarmi o cara", with a text from Metastasio's *Ezio*, was Clitennestra's aria in the
  Munich *Ifigenia in Aulide* of 1738. The Dresden record notes that libretto and score agree completely.
- **Lully.** One comparator flagged a Collasse cross-reference, but that record (1001156164) is *Achille et
  Polyxène*, whose overture Collasse wrote, not the *Temple de la Paix* overture. The anonymous Brussels copy
  is already identified in print: Gustafson (1979) inventories Brussels-926 f. 63v as Lully's *Temple de la
  Paix* overture. It is in `data/literature.csv`.
- **Champein.** "On doit soixante mille francs" is Dubois's couplet in *Les Dettes* (1787). But RISM dates the
  Saint-Omer carillon book that holds the comparator 1780-1785, before the opera, so the tune may be older.
  The attribution stays uncertain.
- **No conflict found:** Baumbach (title page "von F. A. Baumbach"), Lang (DavL 30), Rameau (*Le Temple de
  la Gloire*, RCT 59) and Sarti (*Ciro riconosciuto*). For Grétry, the literature found nothing against him;
  the 1762 date came from the independent review.
- **Not reached:** the Krause (Leo) and Davis (Lang) catalogues, Hochstein's Hasse catalogue, and Maillard
  1999 for the Agen copies.

## Independent review

A read-only Codex review checked all 48 verdicts against the records
([`full-comparison-2026-12-01/codex-review.md`](full-comparison-2026-12-01/codex-review.md)). Every finding was
checked against the record or the cited source before it was applied.
- **Applied:** the Grétry date, the *Proserpine* tune, the other settings of *Candaule*, *Eraclea* and
  *L'Odoacre*, Vadé as a timbre (probable, not rejected), Weber's waltzes as work only, Michele as unresolved,
  and the Champein dating. Also note corrections for Lully, Baumbach, Orlandini, Adam (Küffner arranged the
  guitar version), Grétry's *Théodore* text variant, Hasse, Leo and Baudron.
- **METHOD.md:** the definition of probable now says what practice already was. A literal transposition that
  keeps the rhythm is confirmed; 29 earlier confirmed matches are transposed.
- **Not applied, because it could not be verified:** the review's reading of the Gluck critical catalogue
  (the page renders by script). The Gluck attribution stays disputed on RISM's own evidence.
- **Re-checked:** Ziani, Vinci and the two Varischino copies became new identifications, so they were read
  blind in a second round ([`full-comparison-2026-12-01/blind2/`](full-comparison-2026-12-01/blind2/)): five
  tests and three controls, one fresh reader. Results:
  - All five tests picked the matched copy.
  - The rivals also called the same were the other Modena *Odoacre* copy and another anonymous *Candaule*
    copy at Modena (850013767).
  - **One control drew a "same".** The control compared the Allegro (1.3.1) of a Schwerin concerto
    (240004852) with the Allegro (1.3.1) of a Vivaldi concerto arrangement (806532833), a lead rejected in
    September. Checked by hand, the two share a descending scale and a rising triad in the same rhythm, a
    fifth apart. But the Vivaldi movement opens with the triad and the anonymous one with the scale, and the
    concertos' other movements differ, so the rejection stands.
  
  Their literature check ([`literature2/result_1.json`](full-comparison-2026-12-01/literature2/result_1.json),
  merged into `literature-check.json`) found no conflict:
  - **Varischino:** the words are already in the Venice *Odoacre* libretto of 1680, so they are not a Naples
    addition. Lodi's 1923 Estense catalogue lists both Modena copies without composer.
  - **Vinci:** Strohm places "Le belle che s'accendono" in Vinci's *Eraclea* (1724, Act II scene 7), written
    for Farinelli.
  - **Ziani:** Woyke's catalogue lists "Sì bella bocca" (Act I scene 8) in aria collections headed Ziani.

## Follow-ups

- The catalogue-number check (`CATNO` in `tools/leads.py`) does not recognise "GluckWV". The two Gluck copies
  were caught by the names-composer test instead.
- Anonymous copies the blind readers found to be the same music are further copies of these identifications.
  They are not added here.
- The evidence builder compares at most 12 of a composer's copies. For Lully that understates how many copies
  share the opening.
- A few blind item IDs recur across rounds. The scores are unaffected, since each round is scored separately,
  but a future re-issue keyed only by item ID could mix rounds.
