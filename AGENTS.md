# Working in this repository

This repository finds composers for music that [RISM](https://rism.online/) catalogues as
"Anonymus". It compares each anonymous copy's incipits (encoded opening bars) with attributed
copies, then reviews every candidate. A person using it will usually ask for something like:
- "search the next genre";
- "has RISM changed anything?";
- "check these matches before we report them";
- "draft the report to RISM".

Do the setup below first, then carry on with the request without waiting to be asked again.

## Setup, at the start of every session

1. **uv.** Check `uv --version`. If it is missing, tell the person in one line that you are
   installing [uv](https://docs.astral.sh/uv/) (Astral's Python project manager, installed per user,
   no admin rights) and install it:
   - macOS or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`, or `brew install uv`;
   - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`.
2. **Environment.** `uv sync --frozen` installs Python 3.13 if needed, plus the locked dependencies
   (Verovio, pytest) into `.venv/`. Always run tools as `uv run python tools/<name>.py`.
3. **Check.** `uv run python -c "import verovio"`. On failure, show the person the error rather than
   working around it.
4. **RISM cache.** Tools read RISM Online's JSON-LD API through `tools/rism.py`, which caches every
   response in `.cache/rism/`. The cache is not committed (about 4 GB after four genres), so a fresh
   clone fills it as the tools run.
   - The first export or test run of an existing genre can take a long time while it fetches.
   - Requests are sequential and retried; do not parallelise them against rism.online.
   - Verdicts were made against the cached copies. To see what RISM has changed since, run `tools/recheck.py`, which keeps live copies apart in `.cache/rism-live/`.
5. **Search service**, only once a literature check starts: run `uv run python tools/searchd.py` in
   the background and confirm with `curl -s 127.0.0.1:8790/health`.
   - Internet Archive full-text search works without a key.
   - Google Books search needs `GOOGLE_BOOKS_API_KEY` in the service's environment. If it is not set, say once that Google Books search is unavailable and how to add it (a free key from the Google Cloud console, exported before the session starts), then use the other sources.
   - Never ask the person to paste a key into the conversation.

Do not install anything beyond the above without asking.

## What is where

- [METHOD.md](METHOD.md): the pipeline, what each verdict, attribution and prior value means, and the limits. Read it before any research task.
- `data/verdicts.csv`: the source of truth, one hand verdict per lead.
- `data/reviewed_incipits.csv`: blind and hand reviews of single incipit pairs. They set the incipit counts.
- `data/literature.csv`: copies already identified in print.
- `data/attribution_resolutions.csv` and `data/prior_resolutions.csv`: written reasons that tests require before a flagged lead may be called secure or new.
- `data/rism_updates.csv`: anonymous records RISM has since changed.
- `research/`: reports of each check, with their raw evidence. [research/verification-2026-11-29.md](research/verification-2026-11-29.md) is the model for a verification round.
- `prompts/`: the instructions given to blind readers and literature agents.
- `runs/<slug>/larue.json`: LaRue hits for unmatched sources (citations and RISM ids only), written by `tools/larue.py search`.

## Where to begin, by request

- **Search the next genre.**
  1. Follow "Adding a genre" in METHOD.md (`discover.py`, `leads.py`, `review.py`, `verdict.py`). The order is in `data/genres.json`.
     - `leads.py` applies one lead rule with four conditions (METHOD.md, step 2): the quick rule on the search hits, a full comparison for sources the quick rule leaves without a lead, then LaRue and the local search for sources still without one. Leads from the last three carry `"rule": "full comparison"`, `"LaRue"` or `"local search"`; review them like any other.
     - The full comparison earns its keep on sources where one attributed copy matched among many hits. Where several composers share an opening it almost never finds a winner, so expect few leads from those.
     - For symphonies and overtures, also run `tools/larue.py search <slug>` before `leads.py`. It needs `tools/larue.py fetch` (LaRue's text, into `.cache/larue/`) and the RISM export (`tools/rism_export.py fetch` then `parse`, about 540 MB, into `.cache/rism-export/`). Leads from it carry `"rule": "LaRue"`. LaRue's text is CC BY-NC-SA: never commit it, or any incipit letters taken from it; cite LaRue by line, page and composer.
     - Then run `tools/local_search.py` (one pass over the RISM export for every genre, about two minutes; needs `tools/rism_export.py fetch` and `parse`) and `leads.py` again. It writes `runs/<slug>/local.json`; leads from it carry `"rule": "local search"`. Add the new genre to `GENRES` in `tools/local_search.py`.
  2. Before a new genre's matches count as identifications, give them the blind re-read and the literature check below.
  3. Run `tests/` and fix what it flags, rather than editing the tests to pass.
- **Has RISM changed anything.** Run `uv run python tools/recheck.py <out.json>`.
  - It compares live RISM records with the cached ones for every unreported match and every attributed copy the match relies on.
  - Every record shows an `incipits` change, which is rendering drift. Read only the substantive fields.
  - Record a resolved copy in `data/rism_updates.csv` and move its prior to `anonymous-record`.
- **Blind re-read.**
  1. `uv run python tools/blind.py build <dir>` writes test and control packets. For matches added since the last round, use `tools/blind.py build research/<round>/blind --new --controls 4 --review blind-YYYY-MM-DD`, which builds items only for confirmed leads not yet in `data/reviewed_incipits.csv`. `tools/blind.py movements <dir>` writes a search for incipits the automatic comparison did not count.
  2. Each batch goes to a separate session or subagent that sees only `prompts/blind-reader.md` and its batch file: no repository, no names, no web. If your agent cannot start one, say so; a reading made with the data in view is not blind.
  3. `tools/blind.py score <dir>` scores the answers. `tools/blind.py csv <dir> ...` rebuilds `data/reviewed_incipits.csv`: a pair counts only if every blind reading of it was "same".
     - Pass every archived round's directory, not just the new one; `BLIND_ROUNDS` in `tests/test_data.py` lists them. Add the new round there.
     - Check that the rebuilt file only gains rows.
  4. Check by hand every case where a reviewer also called a decoy the same. It is either another copy of the same work, a shared borrowed theme, or a conflicting attribution.
  5. If the decoder (`tools/notation.py`) changes, re-issue the affected items with `tools/blind.py reread`.
- **Has LaRue anything to say.** `uv run python tools/larue.py crosscheck <out.json>` lists, for every symphony and overture match, whether LaRue names our composer, another composer, or only an anonymous copy. A different name is a conflict for the literature check; an anonymous LaRue line at our copy's library beside the named line may mean LaRue had already placed the copy.
- **Literature check.**
  1. `uv run python tools/literature.py groups <dir>` writes the input files.
  2. Give each group to a research session with `prompts/literature-check.md`.
  3. Before applying any finding, re-check it against the quoted source or the RISM record.
  4. A conflict the literature leaves open makes the attribution `disputed` or `uncertain`. One the standard catalogue considers and rejects is cited in the note. A copy already identified in print goes in `data/literature.csv`.
- **Change a matcher or a lead rule** (`pae.py`, `notation.py`, `leads.py`, `local_search.py`, `larue.py`). Work in this order, so that no lead is read twice:
  1. Write the cases the change must handle as unit tests in `tests/test_matcher.py`: invented Plaine & Easie strings, no cache, no network, the whole file well under a second. CI runs them on every pull request.
  2. Calibrate on the sources that already have reviewed verdicts (`research/local-search-2026-12-01/calibrate.py` is the pattern): how many leads name the confirmed composer, against how many without the change. Tune thresholds here. `tools/local_search.py` caches its export scan in `.cache/rism-export/scans/`, keyed on the export, the targets, its constants and the code it runs, so re-running after changing only the rhythm check or the lead cut takes about 20 seconds instead of two minutes.
  3. Have the code and the calibration reviewed independently (Codex, read-only) before reviewing any lead. For each finding that holds, add a unit test that fails without the fix, then fix it.
  4. Only then produce the leads, once, and review them. Build the blind round and launch the literature groups as soon as the verdicts are drafted; they don't depend on each other, so run them in parallel. Keep literature groups small (`--size 7`) and run several at once.
  5. A last independent review covers the verdicts and the report, not the code again.
- **Report to RISM.** Corrections go to the RISM Editorial Network at contact@rism.info, citing record IDs, or through the "Report an issue" form on a RISM Online record. Draft only when asked, and send nothing without the person's explicit go-ahead.

## Rules that earlier mistakes taught

- **Counting.** Automatic incipit counts are wrong in both directions. A copy encoded without its key signature hides a real match, and contour matching ignores rhythm. Publish reviewed counts.
- **Arrangements.** A potpourri, fantasy or set of variations on someone else's theme identifies the theme, not the arranger, unless the match goes beyond the theme.
- **Rivals.** A rival that shares an opening is a conflict only if it keeps agreeing. Check where it diverges.
- **Copies.** Several RISM records can describe one manuscript. Count shelfmarks, not records.
- **Prior identification.** "Not noted in RISM" does not mean unknown to scholars. Check the composer's thematic catalogue, and say what could not be reached.
- **Notes.** Cite RISM's own incipit labels and record numbers, and never computed movement numbers; the tests enforce this. Pages state current findings; history belongs in Git and `research/`.
- **Review.** After each substantive change, have an independent reviewer (another model or a person) review it read-only, and apply only the findings that hold up against the records. Re-check any fact a reviewer or research agent supplies before it goes into a note.
- **Long-running decoding.** Verovio segfaults on some malformed incipits. Decode many incipits only through `notation.events_many`, which runs Verovio in a worker process, so a crash costs one incipit instead of silently ending the run; and check a script's exit code before reading its output file.
- **Running Codex as the reviewer.** `codex exec` reads stdin into its prompt, so run it as `codex exec -s read-only ... < /dev/null`. Otherwise a background run waits forever on stdin.

## Checks before committing

```sh
uv run pytest -q
uv run python tools/export.py
uv run python docs/_build_site.py
uv run python tools/readme_table.py
```

`tests/test_data.py` checks the data and verdicts; `tests/test_matcher.py` unit-tests the matchers.
CI runs both and fails if `docs/` is stale. Include the rebuilt site and README when data
changes.

## Repository hygiene

- Do not commit the cache, API keys, private conversation text or absolute local paths; a test checks for paths.
- Commit, push or open a pull request only when the person asks.
- Contacting RISM or a library needs an explicit request; a research task by itself does not authorise sending messages.
