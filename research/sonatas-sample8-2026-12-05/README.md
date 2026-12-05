# Sonatas, eighth sample, 5 December 2026

200 more anonymous sonatas, drawn at random (seed 20261205) from the 1,912 that the first seven samples
(seed 2026, [sonatas-pilot-2026-12-01](../sonatas-pilot-2026-12-01/README.md); seed 20261203,
[sonatas-sample2-2026-12-03](../sonatas-sample2-2026-12-03/README.md); seed 202612033,
[sonatas-sample3-2026-12-03](../sonatas-sample3-2026-12-03/README.md); seed 20261204,
[sonatas-sample4-2026-12-04](../sonatas-sample4-2026-12-04/README.md); seed 202612045,
[sonatas-sample5-2026-12-04](../sonatas-sample5-2026-12-04/README.md); seed 202612046,
[sonatas-sample6-2026-12-04](../sonatas-sample6-2026-12-04/README.md); seed 202612047,
[sonatas-sample7-2026-12-04](../sonatas-sample7-2026-12-04/README.md)) left out, from the same list of 3,212
anonymous sonata records with incipits. `discover_sample.py` appends them to `runs/sonatas/results.json`, and
`data/genres.json` now records the genre as a sample of 1,500; the other 1,712 are not yet searched. The 200 went
through discover.py's search, the lead rule and the local export search, then hand verdicts (`verdicts.py`), a
blind re-read, a literature check and an independent review by Codex. All 200 have encoded notes and are headed
Anonymus.

The rerun leaves the results, leads and local-search entries of the first 1,300 sources unchanged.

| Stage | Sources |
|---|---|
| Sampled | 200 |
| RISM's incipit search returned at least one other-source candidate | 67 |
| Leads | 35 leads on 33 sources (26 quick rule, 2 full comparison, 7 local search) |

## Hand review

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 1001311590 | Chelleri | quick | confirmed | a Matlock 'Sonata per il Cembalo' is 'Sonata I' of a Chelleri keyboard print in all three movements; a Longleat copy 'Del Sig.re Kelleri' agrees a tone lower |
| 250003510 | Pleyel | quick | confirmed | 'Sonate. 33' of a Halle keyboard book is the Andante of the Leipzig 'Sonatatine IV' (BenP 577), 22 notes |
| 400187605 | Pleyel | local | confirmed | a Basel 'Sonatina' is the Saarbrücken 'Sonata III' (BenP 331/2, 135/4) in both movements; the same Basel book holds that set's 'Sonata I' (sample 7) |
| 410006822 | Gyrowetz | quick | confirmed | the three incipits of a Fribourg '3. Sonata' are movements of Gyrowetz's 'Sonata III' and 'Sonata I' in Prague |
| 450032076 | Schmoll | quick | confirmed | a Rheda violin part is the violin of Schmoll's 'Sonata III' in Frankfurt, 12 notes and the following bar's rest |
| 451509360 | Schickhardt | quick | confirmed | no. 58 of a Wolfenbüttel flute book is the Allemande of a Schickhardt trio in Schwerin, 13 notes |
| 451509529 | Finger | quick | confirmed | no. 119 of a Wolfenbüttel woodwind book is the Grave of Finger's 'Troisieme Sonnate' in Rochester, 11 notes; a London copy marked 'Finger' agrees in E major |
| 500000640 | Schulthesius | local | confirmed | an Omiš sonata opens like a Schulthesius sonata in Montecassino, 13 notes |
| 500230725 | Pleyel | quick | confirmed | a Zagreb 'Sonatina' is a printed Pleyel keyboard arrangement (BenP 309/iiia), 20 notes |
| 500230730 | Pleyel | quick | confirmed | a Zagreb Allegretto is the keyboard arrangement of the Allegretto of the quartet BenP 312, 11 notes |
| 500230735 | Pleyel | local | confirmed | a Zagreb Andantino is the Pleyel arrangement BenP 501/2, 15 notes |
| 551002892 | Haslinger | quick | confirmed | a Prague 'Sonatina I' is the first sonatina of Haslinger's *Musikalischer Jugendfreund* in both movements |
| 700009638 | Honauer | local | confirmed | 'Sonata V' of six Brussels keyboard sonatas is the 'Sonata V.' headed Honauer in the Brussels Conservatoire, 14 notes |
| 800247909 | Paisiello | quick | confirmed | a one-movement London sonata for violin and piano is Paisiello's capriccio RobP 8.14/36, in three named copies |
| 850667212 | Rinck | quick | confirmed | a Naples organ sonata is Rinck's sonata 'ex D#. 5.' in Brescia, 14 notes |
| 850778383 | Rauzzini | quick | confirmed | the first of six Parma sonatas for harpsichord and violin is 'Sonata I' of a Rauzzini print, 11 notes |
| 1001035489 | Wilms | quick | confirmed, disputed | 'Sonata I' of an anonymous Einsiedeln print is a Mainz sonata 'pan Wilms'; RISM's record of the print gives Steibelt as doubtful |
| 400061334 | Ruge | local | confirmed, disputed | a Sion flute part is the Posato assai of Ruge's flute duet 'Sonata 5.' in Copenhagen; the Karlsruhe record says a duet attributed to 'Ferrari' has the movement too |
| 1001311590 | Keller (Chelleri) | quick | confirmed, uncertain | the same sonata, in a Beuron copy RISM heads Keller as alleged; the reviewed composer is Chelleri |
| 250011013 | Manfredini | local | probable, disputed | the Andante of a Gotha sonata has the tune of an aria 'O Jesu amate' copied 'Authore Manfredini', 13 notes; one movement of three, and a later pencil note on the copy names Felici |
| 1001054404 | Häußler | quick | unresolved | a Berlin trio Adagio and Häußler's song 'Ein Geist der auf zur Gottheit strebt' share nine pitches in other metres |
| 119787 | Tartini | quick | unresolved | a Berkeley violin Allegro has the pitches of the finale of Tartini's concerto D. 109, in even eighths |
| 451009660 | Fränzl | quick | unresolved | a Roman popular tune, 'L'invito all'ottobrata', has the pitches of a Fränzl trio finale's theme in another metre |
| 552002017 | Gasparini | full | unresolved | the pitches of a two-bar Gasparini incipit, in eighths for triplets |
| 900005077 | Vanhal | quick | unresolved | a New Haven four-hand Allegro has the descending sequence of a Vanhal symphony finale; the other movements differ |
| 10 others | Köhler, Haydn, Telemann, Caldara, C. P. E. Bach, Donizetti, Kzeilh, Clérambault, Guglielmi, Carulli | full for Caldara, local for C. P. E. Bach, quick for the rest | rejected | one note at an offset, a scale or arpeggio in other values, or no agreeing incipit; three of them dated before the composer could have written the music |

BLIND

So 16 of the 200 are new identifications with the composer secure (Chelleri, Pleyel five times, Gyrowetz, Schmoll,
Schickhardt, Finger, Schulthesius, Haslinger, Honauer, Paisiello, Rinck, Rauzzini), and two more are new with a
disputed attribution (Wilms, Ruge). The Keller lead is the Chelleri sonata under a heading the review takes to be
wrong. One is probable (Manfredini), five are unresolved, and ten leads are rejected.

One more anonymous concordance came up under the automatic rule: a second duet in the two Poreč manuscripts (ZMP
11922 for oboes, ZMP 13700 for flutes) that gave sample 4 its concordance, all three movements a fourth apart.
