# Sonatas pilot, 1 December 2026 (not on the site)

100 anonymous sonatas drawn at random (seed 2026) from RISM's 3,212 with incipits, run through
discover.py's search, the lead rule and the local export search. Hand review only; no blind re-read or
literature check yet. Files: `discover_sample.py` and `local_sample.py`, and the run itself in `run/` (results, leads,
local search). The run is kept out of `runs/` so the export and tests leave it alone; to rerun or
continue, copy `run/` to `runs/sonatas-pilot/` and run the commands in `local_sample.py`, then remove it
again or add verdicts for every lead.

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
