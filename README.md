# RISM: naming the anonymous

[RISM](https://rism.online/) (Répertoire International des Sources Musicales) catalogues about
1.6 million music manuscripts and prints. About 297,000 are listed under "Anonymus", and most
of those carry incipits, the encoded opening bars of each movement. This repository searches
those incipits against the attributed ones and compares every candidate incipit by incipit, one genre at a time.

The results, with each anonymous copy's movements rendered next to the attributed copy's, are at
**https://aaymeloglu.github.io/rism-attributions/**.

## Results so far (5 December 2026)

| | Symphonies | Concertos | Sonatas | Overtures | Operas |
|---|---|---|---|---|---|
| Anonymous sources with incipits searched | 878 | 899 | 1,500 of 3,217 (sample) | 329 | 1,771 |
| Anonymous sources with a lead, reviewed | 155 | 121 | 221 | 54 | 245 |
| Same music as an attributed copy | 83 | 46 | 99 | 29 | 138 |
| of which new, composer identified | 62 | 29 | 68 | 23 | 41 |
| of which new, composer uncertain (disputed, uncertain, several composers, surname only, modern copy or compilation) | 11 | 4 | 15 | 2 | 18 |
| of which the anonymous title already names the work (one known composer) | 0 | 0 | 0 | 1 | 44 |
| of which already noted in RISM | 10 | 13 | 16 | 3 | 35 |
| Probably the same music (transposed, arranged, partial, or part of a vocal work) | 20 | 18 | 24 | 7 | 29 |
| Unresolved | 10 | 5 | 24 | 4 | 8 |
| Rejected | 42 | 52 | 74 | 14 | 70 |

A source with leads in more than one genre is counted once, under the genre searched first. 16 symphony, 10 concerto, 15 opera, 24 sonata and 3 overture
matches agree in two or more movements or numbers; the others agree in one, sometimes
in more than one part of it. Many
anonymous "symphonies" turn out to be opera overtures (Galuppi, Sacchini, Mysliveček, Cimarosa,
Paisiello, Naumann's *La clemenza di Tito*), single movements of larger works, or arrangements.
The concertos include Weber's Clarinet Concertino and Rosetti's clarinet concerto MurR C62 (both
written for B-flat clarinet, a whole tone above concert pitch), Mozart's K. 175 and a run of
Giuseppe Sammartini concertos in the British Library's Royal Music collection. Among the operas,
many anonymous arias turn out to be one composer's setting of a much-set libretto (Hasse's
*Didone abbandonata*, Sarri's, Perez's), German or Latin versions of Italian numbers (*Una cosa rara*,
a Hasse aria with the Latin words "Veni mi Jesu care"), or arias a composer reused in another opera. Among the overtures, three anonymous "quartets" in a
Cambridge set of arrangements (GB-Cmc F.4.35) are French overtures, one from Desmarest's *Circé* and two
from suites attributed to Farinel; a sinfonia Dresden bound into Cimarosa's *L'infedeltà fedele* is the one
from his *L'amor costante*; and others come from Conti's *Clotilde*, Rameau's *La naissance d'Osiris* and
Handel's *Rodrigo* overture, in an anonymous arrangement for *The Alchemist*. Thirty-eight pairs
of anonymous copies agree with each other from the start of two or more differently numbered
incipits; each was compared by eye (35 same music, 3 probable). RISM already documents 28 of
the pairs; ten have no explicit concordance found in the checked records. They are listed as
[anonymous concordances](https://aaymeloglu.github.io/rism-attributions/concordances.html).

A match means RISM holds an attributed copy of the same music. It does not settle a disputed
authorship. Every new match was re-read blind and checked against the composers'
thematic catalogues where these could be reached ([verification report](research/verification-2026-11-29.md));
three turned out to be identified in print already, and catalogues that could not be read may list others.
Nothing has been reported to RISM yet. See [METHOD.md](METHOD.md) for the pipeline, what each
verdict means, the checks, and the limits. The research was done by Claude (an LLM); successive
reviews by Codex (another LLM) led to the current verdicts, checks and descriptions.

A [first manuscript and catalogue check](research/source-check-2026-09-27.md) supports the
Seyffarth identification with longer passages in both manuscripts. Benda and Rosetti received
more limited checks; unavailable images and thematic-catalogue source lists are recorded there.

## Continuing the work

To continue or fork the work with an AI coding agent (Claude Code, Codex and the like), start
from [AGENTS.md](AGENTS.md): setup, where each kind of task begins, and the rules earlier mistakes
taught. Its pipeline runs on any machine with network access to rism.online.

## Layout

```
data/verdicts.csv                 verdict, attribution, prior documentation and note for every lead (the source of truth)
data/attribution_resolutions.csv  written reasons why a flagged attribution is still secure
data/prior_resolutions.csv        written reasons why an anonymous record that mentions the composer does not document the match
data/concordance_verdicts.csv     verdict for every automatic anonymous-to-anonymous candidate
data/work_aliases.csv             sourced alternative titles (Rosalieb = Le petit chaperon rouge) for the title check
data/reviewed_incipits.csv        blind and hand reviews of single incipit pairs; they set the published incipit counts
data/rejected_witnesses.csv       automatic witnesses found on review to be other music, left out of the copy counts
data/literature.csv               copies already identified in print
data/rism_updates.csv             anonymous records RISM has changed since they were reviewed
data/attributions.json            generated: verdicts joined with RISM records and incipits (what the site shows)
data/anonymous_concordances.json  generated: anonymous copies matching each other on 2+ movements
data/genres.json                  burndown: anonymous sources with incipits per RISM subject
runs/<genre>/results.json         search hits per anonymous source
runs/<genre>/leads.json           graded leads with evidence
tools/                            rism.py (cached API client), pae.py (Plaine & Easie pitches), context.py (catalogue checks),
                                  discover/leads/export/genres (pipeline), review.py and verdict.py (reviewing leads),
                                  blind.py and notation.py (blind re-read), literature.py and searchd.py (literature check),
                                  recheck.py (live RISM comparison), readme_table.py (README results table)
prompts/                          instructions for blind readers and literature-check agents
research/                         reports of each check, with their raw evidence
docs/                             the site; uv run python docs/_build_site.py regenerates it
tests/                            verdicts vs catalogue flags, parser, data/site consistency; CI fails if docs/ is stale
```

## Data

Catalogue data and incipits are from RISM, licensed CC BY 4.0. Incipits on the site are rendered
in the browser with [Verovio](https://www.verovio.org/).
