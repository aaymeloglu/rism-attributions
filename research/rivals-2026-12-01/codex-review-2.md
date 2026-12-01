The published tier counts and all four `leads.json` files reproduce exactly. Two endpoint bugs remain. Both affect rival labels in the current cache, but neither changes which sources receive leads.

**Medium — Triage drops some equally long witnesses.** `_composer_evidence()` checks the witness lists returned by `compare()`, which omit secondary, non-counting overlaps of five to seven pitches. In concerto **600236793**, the winner matches 11 pitches. Marschner’s `1.19.2` matches five and stops internally, while his `1.24.1` in the same record (**270001828**) matches all five of its pitches. Triage drops the second witness and labels Marschner `diverges`. Including the omitted witnesses in memory changed rival labels for 13 genre entries and changed no tiers. [Witness filter](tools/leads.py:224) · [Endpoint test](tools/leads.py:102)

**Medium — Equally long alignments within one witness can hide an endpoint.** In opera **806934783**, Piazza’s `1.1.2 Allegro` (**450012902**) matches seven pitches at offsets `(0, 0)` and `(7, 0)`. The anonymous incipit has 14 pitches, so the second alignment reaches its end. `anchored()` keeps the first alignment, and triage labels Piazza `diverges`. The source remains a tie. [Alignment selection](tools/pae.py:191) · [Divergence decision](tools/leads.py:148)

**Low — The documentation omits the conservative endpoint assumption.** Both documents describe an observed endpoint. The intended rule also treats another witness at least as long as the selected one as reaching an end, even when both matches stop internally. The research note also shows `--triage` without the required output path. As printed, that command falls through to ordinary lead generation and writes `leads.json`. [METHOD](METHOD.md:24) · [Research rule](research/rivals-2026-12-01.md:10) · [Research command](research/rivals-2026-12-01.md:103) · [CLI dispatch](tools/leads.py:323)

The other claimed fixes hold. A rival with no five-pitch witness on any winner-counted incipit stays `lacks` and forces a tie. The selected alignment uses `offset + n >= length`. Triage examines every candidate copy, and a runner-up level on counted numbers and best counted overlap forces a tie. The separate lead-evidence writer still uses the first 12 copies. None of the 17 second-pass symphony leads exceeds that cap. [Triage evidence](tools/leads.py:94) · [Tie decision](tools/leads.py:136) · [Lead-evidence cap](tools/leads.py:230)

| Genre | Sources triaged | A | B | Tie | None |
|---|---:|---:|---:|---:|---:|
| Symphonies | 171 | 0 | 17 | 114 | 40 |
| Concertos | 185 | 0 | 7 | 139 | 39 |
| Operas | 380 | 0 | 39 | 277 | 64 |
| Overtures | 60 | 0 | 2 | 46 | 12 |

I regenerated all four lead files in memory with zero cache misses. All four matched the committed files byte for byte. Concertos, operas, and overtures also matched their pre-second-pass versions. Symphonies has **123 first-pass leads and 17 second-pass leads on 17 distinct sources**. Those 17 source–composer pairs match the 17 added symphony verdict rows exactly: 3 confirmed, 2 probable, 4 unresolved, and 8 rejected. No files were modified.