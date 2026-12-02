# Sonatas sample, 1 December 2026

100 anonymous sonatas drawn at random (seed 2026) from RISM's 3,212 with incipits, run through
discover.py's search, the lead rule and the local export search, then reviewed like any genre: hand
verdicts (`verdicts.py`), a blind re-read and a literature check. The site lists sonatas as a sample of
100; the other 3,112 are not yet searched. Files: `discover_sample.py` (writes `runs/sonatas/results.json` for the sample) and `local_sample.py`
(the local search for one genre). The run itself is in `runs/sonatas/`.

| Stage | Sources |
|---|---|
| Sampled | 100 |
| Any hit in RISM's search | 47 |
| Shared opening among several composers (tie, no lead) | 17 |
| Leads | 20 leads on 19 sources (15 quick rule, 2 full comparison, 3 local search) |

Hand review:

| Source | Composer | Rule | Verdict | Why |
|---|---|---|---|---|
| 400014453 | Edelmann | local | confirmed | Allegro moderato matches his D major sonata (BenE 1.5) and three other copies, 15 pitches with ornaments |
| 500000639 | Schulthesius | quick | confirmed | Allegro matches his D major sonata in three copies, grace note included |
| 806933997 | Finger | full comparison | confirmed | same rhythm and line a minor third apart, against the 17th sonata of a US-R collection (attribution from its table of contents) |
| 850508958 | Zipoli | full comparison | confirmed | 24 pitches identical with a Zipoli corrente (GB-Lam) |
| 859000310 | Cimarosa | local | confirmed | organ arrangement of the Terzetto from Gli Orazi ed i Curiazi (6 copies) |
| 400112628 | Vschejanski | quick | confirmed, uncertain, already documented | all 3 movements; the attributed copy is "alleged" and already cites this one |
| 1001374305 | Favart | quick | probable, work-only | one movement is a vaudeville air from Le coq de village; names the tune, not a composer |
| 450065091 | Vivaldi | quick | probable, already documented | the Siciliana is the Largo of RV 810; the record already says RV 806/3 |
| 850001597 | Cimarosa | quick | probable | organ version of the Giannina e Bernardone sinfonia, but only one figure twice |
| 850609966 | Corelli | quick | probable | viola part of op. 5 no. 6's Allegro, transposed, figuration |
| 854004313 | Handel | quick | probable | 8 notes, same organ-arrangement collection (I-Ria Vessella) as an op. 6 excerpt |
| 850023629 | Schröter | quick | already identified (concertos) | |
| 8 others | Weiske, Schmidt, Schuster, J. P. S. Schmidt, Sancho, Leibl, Galuppi, Jerusalem | | rejected | arpeggios, repeated-note sequences, turn figures, metre and tempo mismatches |

## Blind re-read and literature check

[`blind/`](blind): the five new matches (Edelmann, Schulthesius, Finger, Zipoli, Cimarosa) were each read
"same" for the expected copy. For Zipoli and Finger the reader also called a decoy the same: in both it is an
anonymous copy of the same music (Poreč HR-PORzm ZMP 13701; Uppsala Instr. mus. i hs. 134:11), not another
composer. Both controls were also called the same as other anonymous copies (the Częstochowa symphony cluster
PL-CZ III-324/III-984/III-321, and a Chicago copy of "Perch'il fato vuol così"); that is correct reading, not a
false match, and names no composer.

Two anonymous-to-anonymous concordances came up in the export and are recorded in
`data/concordance_verdicts.csv`: the Fulda and Köln copies of a G major sonatina (1001058841, 450061809), and
two organ sonatas in Cres (500500410, 500500615).

[`literature/`](literature): no conflicting attribution found for the five. The Zipoli piece is headed "Gavotta" in
the anonymous copy and "Corrente" in the London one; other Zipoli copies place it as the Gavotta of the B minor
suite in the Sonate d'intavolatura (1716). The Finger sonata's attribution rests on the table of contents of the
Rochester manuscript; the literature reached lists the anonymous London copy only as anonymous (Hughes-Hughes
1909). The Cimarosa piece is the terzetto "Germe di illustri eroi"; the anonymous Venice copy is listed without a
composer in its printed catalogue (CFMI 13).
