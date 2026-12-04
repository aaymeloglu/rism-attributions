# Method

## What gets searched

RISM lists about 297,000 sources under "Anonymus". Most carry incipits: the opening bars of
each movement in Plaine & Easie code, with clef, key signature and time signature. The work
goes one RISM subject heading at a time (Symphonies, Concertos, ...), starting with
multi-movement genres, because agreement across several movements is the strongest evidence
and a single short opening can match by coincidence. Only records whose main creator is
Anonymus count; RISM's Anonymus list also contains records that merely cross-reference it
(for instance a Haydn symphony with an interpolated anonymous minuet).

## Pipeline

1. **Discover** (`tools/discover.py <Subject>`). For every anonymous source in the subject,
   search RISM's incipit index with the first three bars of each movement (four if the three
   bars are very short), filtered to the same key and time signature. A movement matching more
   than 40 records is treated as a stock figure and dropped. Output: `runs/<slug>/results.json`.
2. **Leads** (`tools/leads.py <slug>`). A lead is one anonymous source paired with one
   attributed composer. It is kept on any of four conditions:
   - **Quick rule**, from the search hits alone: that composer's copies match two or more
     incipits, or one that no other named composer matches, provided two or more of the
     composer's copies match or the search returned at most two hits.
   - **Full comparison**, for sources the quick rule leaves without a lead: one opening shared by
     several named composers, or a single attributed copy among many hits. Every incipit of the
     anonymous copy is compared with all the copies of each named composer, and a lead is made only
     when one composer stands apart. Its copies count the most differently numbered incipits (then
     the longest agreement), and it beats the runner-up on one of those two, not on the number of
     copies. Every rival diverges from the anonymous copy on one of the winner's counted incipits:
     every alignment of five or more agreeing pitches with any of its incipits stops at least six
     pitches short of the winner and before the end of either incipit. A rival with an alignment
     that runs to the end of either incipit, or with nothing comparable (its copy may not encode
     that part), makes a tie, and the source gets no lead. The winner and every rival with a
     counted incipit become leads, marked `"rule": "full comparison"`, so the rivals get verdicts
     too. `tools/leads.py <slug> --triage <out.json>` writes every source's outcome without
     writing leads.
   - **LaRue**, for sources still without a lead: Jan LaRue's *Thematic Identifier* (1988, [open on Manifold](https://publish.iupress.indiana.edu/projects/a-catalogue-of-18th-century-symphonies)) lists
     16,547 symphony and overture openings as note letters, each with a composer or "ANON." and a
     siglum. `tools/larue.py search <slug>` matches each anonymous copy's first-violin first-movement
     incipits against it: at least 12 letters (8 with repeats collapsed), agreeing from the start over
     the whole of the shorter string, in the copy's label key or the major or relative minor of its key
     signature. For each composer LaRue names, it shortlists that composer's RISM copies with the same
     opening from RISM's monthly export (`tools/rism_export.py`). `leads.py` makes a lead on those copies
     (`"rule": "LaRue"`), compared like any other. A LaRue name alone, with no RISM copy, makes no lead,
     and neither does a composer RISM's own search had already returned for that source: LaRue gives no
     rhythm, so it cannot break a tie. LaRue's text stays in `.cache/larue/` (CC BY-NC-SA); committed
     files cite it by line, page and composer only. `tools/larue.py crosscheck` compares LaRue with every
     match on the site.

   - **Local search**, for sources still without a lead: `tools/local_search.py` searches RISM's
     monthly export (`tools/rism_export.py`) for attributed copies RISM's own search cannot return:
     in another key or metre, starting a note or two later (a pickup, or a part entering after
     rests), past the first three bars, or behind the 40-hit cap. Candidates are retrieved by staff
     position (letter steps, so any key), then kept only if pitch intervals, key signatures applied,
     agree from at or near both starts for 10 notes (or 8 covering 80% of the shorter incipit), and
     rhythm agrees too for 8 notes (or 6 covering 80%): durations are compared as ratios, so halved
     note values agree, and a duration the decoder cannot read never agrees (`tools/notation.py`
     decodes them with Verovio). The
     candidates are merged with RISM's own results and judged by the quick rule and the full
     comparison; a lead is kept only when that names one composer (by RISM's person ids) and the best local copy agrees
     for 12 notes or more. `runs/<slug>/local.json` records the export it ran on, the candidates and
     the leads (`"rule": "local search"`). On the sources with reviewed verdicts, this cut named the
     confirmed composer in 102 of 109 leads, against 178 of 240 without it; on the sources it was
     built for, review found the same music in 50 of 67
     ([research/local-search-2026-12-01.md](research/local-search-2026-12-01.md)).

   In practice the full comparison pays off for single-copy matches. Shared openings almost never
   resolve: across the four genres, 3 of the 727 sources whose opening several named composers share got a lead
   ([research/rivals-2026-12-01.md](research/rivals-2026-12-01.md),
   [research/full-comparison-2026-12-01.md](research/full-comparison-2026-12-01.md)).


   For each lead the script records:
   - per incipit, every attributed incipit that agrees with it, best first, both from the start
     and with one incipit starting partway into the other (a part entering after rests). The
     reported match is the best witness that counts, so a longer agreement that fails the
     figuration test cannot hide a shorter one that passes; failing witnesses stay listed. Among
     equally long agreements a same-key, same-instrument witness ranks first;
   - each incipit by RISM's own label, instrument and text incipit. No movement numbers are
     computed: RISM's numbering mixes movements, sections, instrumental parts and separate
     pieces, and only reading the record tells which. Where an anonymous incipit matches an
     attributed incipit with a different number, the note cites that number and says what it is;
   - catalogue context (`tools/context.py`): whether an attributed copy's record already cites
     the anonymous copy by RISM id or call number (under its current or a former library);
     whether the attribution is qualified (conjectural, alleged, doubtful), cross-referenced to
     other composers, a bare surname, or carried only by a modern copy; what the anonymous
     record itself says about authorship; whether the matched incipit is labelled as a vocal
     number; whether the text incipits differ (a contrafactum); whether the anonymous title already names the
     attributed copy's work, checked against every title the attributed record carries (standardized,
     on the source, additional) and the sourced alternative titles in `data/work_aliases.csv` (a title that is only a
     genre word and a number, such as 'Sonata III', names no work); whether any match is in a
     different key; whether RISM's title key disagrees with the encoded key signature;
   - the composer's dates against the copy's, and which other composers a five-bar re-search
     returns.

   A triage class (strong, good, plausible, weak, known, date-impossible, date-early) orders
   the review. Composers who died before 1690 are flagged "date-early" for review, not
   rejected: a "symphony" can be an older sinfonia or a later arrangement.
3. **Review** (`tools/review.py <slug>` prints each lead's incipits side by side with its flags;
   `tools/verdict.py` records verdicts in `data/verdicts.csv`, checking the vocabulary). Every candidate is judged incipit by incipit: same notes
   in the same order beyond the opening figure, compatible rhythm, and a plausible relationship.
4. **Blind re-read** (`tools/blind.py build <dir>`, then `score <dir>`). Every incipit of a
   confirmed match not noted in RISM is re-read by a reviewer who sees no composer, title or
   RISM number, under an item ID that does not reveal the item's kind. The reviewer gets one
   anonymous incipit and up to four lettered candidates, with the notes decoded bar by bar, rhythm and
   tuplets included, by Verovio (`tools/notation.py`). Decoys are chosen to be hard: other incipits
   RISM's own incipit search returns for the same opening, candidates that failed for that copy,
   then the most similar incipits in the compared pool. Where the matched incipit's metre differs
   from the anonymous one, a decoy shares it where the pool allows. Counted matches are tested against the copy they
   matched. Uncounted incipits are tested against the best-agreeing incipit of the composer's
   copies, and the review decides whether they count. Controls from copies whose leads were all
   rejected check that the reviewer does not simply pick something. `tools/blind.py csv` builds
   `data/reviewed_incipits.csv`: a pair counts only if every blind reading of it was "same", and the
   file sets the count in both directions. Tests require a blind confirmation for every new match
   with the composer identified and trace every blind row to the archived answers.
5. **Literature check.** Each attribution is checked against the composer's thematic catalogue
   and other literature reachable through Google Books, Internet Archive full text and library
   catalogues. A conflicting attribution that the literature leaves open makes the attribution
   disputed or uncertain; one the standard catalogue considers and rejects is cited in the note.
   A copy already identified in print goes in `data/literature.csv` and is labelled on the site.
6. **Export and build** (`tools/export.py`, `python3 docs/_build_site.py`, `tools/readme_table.py` for the README table). Joins verdicts
   with the evidence into `data/attributions.json` and builds the site. A source with leads in
   several genres (an anonymous "overture" that is also an opera excerpt) appears once, under
   the genre searched first, and its verdict is shared.

## What the automatic score is

`tools/pae.py` reduces an incipit to a pitch sequence: rhythm, rests, ties, grace notes and all
but the first note of a chord are dropped, measure repeats (`i`) and repeated groups (`!...!f`)
are expanded, an accidental holds for that pitch and octave to the end of the measure, repeated pitches are collapsed, and sequences are compared by interval so a
transposed copy still agrees. Each pair is compared with grace notes dropped and kept, since one
copy may write out an ornament that another writes as graces. A stretch that is mostly
broken-chord or tremolo figuration (runs of four or more same-size intervals alternating in
direction, as in E-G-E-G) does not count as a match: accompaniment figures agree with countless
unrelated pieces, which the concerto run made obvious. It is a pitch-contour comparison. It finds candidates and
rejects obvious non-matches; a common scale or arpeggio can agree by chance, so the verdict
rests on reading the incipits, not on the number.

## Verdicts

Each lead gets three separate judgements, because the same music, a secure composer and a new
finding are different questions.

**verdict** (is it the same music?)

| Value | Meaning |
|---|---|
| confirmed | The encoded incipits agree with an attributed copy's, rhythm included, beyond the opening figure. |
| probable | Same music, but arranged, only partly matching, or matching part of a larger or vocal work. A literal transposition that keeps the rhythm is still confirmed. |
| unresolved | Suggestive; needs the manuscript images or a thematic catalogue. |
| rejected | Only a contour fragment, repeated notes or a stock figure agree. |

**attribution** (what does the match say about the composer?)

| Value | Meaning |
|---|---|
| secure | The attributed copies name one composer without qualification, and every other flag has a written resolution in `data/attribution_resolutions.csv`. |
| disputed | Attributed copies or catalogues name other composers too. |
| uncertain | The attribution is qualified (conjectural, doubtful) or itself unverified. |
| name-only | The attributed copy gives only a surname. |
| modern-copy | The attribution rests on a copy made after 1850. |
| shared | The work had several composers (acts or sections by different hands); the match identifies the work, and the note says whether the number's own composer is settled. |
| work-only | The match identifies the work or number (a pasticcio or ballad opera catalogued under "Compilations"), not a composer. |

**prior** (is the concordance new?)

| Value | Meaning |
|---|---|
| new | Neither record notes the other copy. |
| anonymous-record | The anonymous record already names the composer of this music or its catalogue number. A record that mentions the composer for something else (another movement, the opera a piece is bound into) stays new, with the reason in `data/prior_resolutions.csv`. |
| comparator-record | An attributed copy's record already cites the anonymous copy. |
| title-names-work | The anonymous title already names the work, and that work has one known composer. When the title is a libretto set by many composers, the find stays new and the note says whose setting it is. |

When RISM's heading on the attributed copy names the wrong person (a father for his son), the
reviewed composer goes in `identity`; `composer` keeps RISM's heading, and the site shows both.

`date` is the day a lead was first identified (confirmed or probable, with no unresolved or rejected
verdict since), or for other leads the day they reached their current verdict. `tools/verdict.py` sets
it and keeps it when a lead moves between confirmed and probable or only the note changes. The site's Identified column shows, for each same-music or probable copy,
the earliest date among its leading candidates, and lists the newest first.

The note says what matched, in the records' own terms: which incipits, which incipit of the
attributed copy (by RISM number and title), and what that is (an overture, an aria, a keyboard
part of a first movement, the opening of a separate duet).

## Checks

`tests/test_data.py` fails the build when a verdict ignores what the tools found: a lead whose
comparator already cites the anonymous copy marked new; a qualified attribution marked secure
(never allowed); any other attribution flag, on the attributed copies or in the anonymous
record's own authorship notes, on a secure lead without a written resolution (mentioning a flag
is not resolving it); a match with a differently numbered incipit whose note does not cite it;
a computed movement numeral in a note; a match with a vocal number, or under different words,
whose note does not say so; a transposition claim the keys do not show; a title key that
disagrees with the encoded key signature and goes unmentioned; an anonymous concordance
candidate without a verdict. Each of these reached the site at least once before the check
existed.

## Anonymous concordances

Pairs of anonymous sources whose incipits agree, both from the start, on two or more
differently numbered incipits are candidates. Each gets a verdict in
`data/concordance_verdicts.csv` (same, probable, rejected) after comparison by eye; only same
and probable pairs are published, and a rejected pair stays rejected on regeneration. Pairs whose records already point at each other
(RISM's related-source links, or a note citing the other copy) are marked as already linked:
verified, not new. Explicit full-shelfmark citations in notes can omit the library siglum
when both copies are in the same library. A former shelfmark alone is not treated as a
concordance; abbreviated or ambiguous references still need review.

## Limits

- Most confirmations rest on one encoded movement, often three to five bars; the site says how
  many movements each match covers.
- A match transfers RISM's attribution of the other copy, so it cannot settle a disputed
  authorship.
- Only music with an attributed copy in RISM can be found this way. Most anonymous sources have
  none; the composers' printed thematic catalogues are the next place to look.
- "Not noted in RISM" is not "unknown to scholars": a thematic catalogue may already list a
  copy. The literature check covers what is reachable online; many catalogues are visible only as
  snippets or not at all (see the [verification report](research/verification-2026-11-29.md)).
- Unencoded movements and sections are neither matches nor mismatches; the site reports
  matches as "k of n encoded incipits", after review, with the number of attributed copies that agree. That number
  is a lower bound: a manuscript counts once by library and shelfmark, a print once per RISM print record, and an
  automatic witness only if it agrees for eight pitches, as many as the shown match, or through the last note of
  its own incipit, and is not listed in `data/rejected_witnesses.csv`.
- The research and incipit comparison were done by Claude (an LLM). Successive reviews by
  Codex (another LLM) led to the three-part verdict, the catalogue checks,
  the incipit-label descriptions and the parser fixes. A first, limited
  [manuscript and catalogue check](research/source-check-2026-09-27.md) on 27 September 2026
  records exactly which images were inspected and where access remains incomplete.

## Adding a genre

```
python3 tools/genres.py                 # refresh counts; set "run" for the genre in data/genres.json
python3 tools/discover.py Concertos     # writes runs/concertos/results.json
python3 tools/leads.py concertos        # writes runs/concertos/leads.json
python3 tools/review.py concertos --brief   # unreviewed leads: agreeing incipits and flags
python3 tools/verdict.py set concertos <anon id> <composer prefix> confirmed --note "..."
python3 tools/verdict.py todo concertos     # leads still without a verdict
python3 tools/export.py                 # fails if any lead has no verdict
python3 docs/_build_site.py
uv run pytest                           # the checks above
```

RISM responses are cached in `.cache/rism/` (not committed), so reruns are cheap.
