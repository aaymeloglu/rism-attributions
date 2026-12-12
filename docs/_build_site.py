#!/usr/bin/env python3
"""Build the GitHub Pages site in docs/ from data/attributions.json and data/genres.json.

Python 3, standard library only. From the repo root:

    python3 docs/_build_site.py

Writes docs/index.html (results and search progress), docs/documented.html (previously
documented matches), docs/r/<RISM id>.html (one page per anonymous source with a finding,
movements side by side) and docs/concordances.html. Incipits are
rendered in the browser by Verovio from the Plaine & Easie code stored in the data.
"""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from pae import expand_repeats  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
REPO = "https://github.com/aaymeloglu/rism-attributions"
RISM = "https://rism.online/sources/"
VEROVIO = "https://cdn.jsdelivr.net/npm/verovio@6.3.0/dist/verovio-toolkit-wasm.js"

STYLE = """
:root { --ink:#1a2130; --muted:#5a6375; --accent:#3f3aa6; --tint:#ecebfa; --rule:#dde1e8; --bg:#f7f8fa; --surface:#fff; --serif:'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif; --sans:'Avenir Next','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif; --mono:ui-monospace,Menlo,Consolas,monospace; --notation:none; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --ink:#e4e8f0; --muted:#9aa3b5; --accent:#aeb0ff; --tint:#262a4d; --rule:#2c3342; --bg:#12151c; --surface:#191d27; --notation:invert(.88); } }
:root[data-theme="dark"] { --ink:#e4e8f0; --muted:#9aa3b5; --accent:#aeb0ff; --tint:#262a4d; --rule:#2c3342; --bg:#12151c; --surface:#191d27; --notation:invert(.88); }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font-family:var(--sans); font-size:16px; line-height:1.5; }
.wrap { max-width:1200px; margin:0 auto; padding:24px 16px 64px; }
h1 { font-family:var(--serif); font-size:34px; font-weight:600; letter-spacing:-.01em; line-height:1.15; margin:8px 0 6px; overflow-wrap:anywhere; }
h2 { font-family:var(--serif); font-size:24px; font-weight:600; margin:32px 0 10px; }
h3 { font-family:var(--serif); font-size:19px; margin:24px 0 8px; }
p.lede { color:var(--muted); max-width:80ch; margin:0 0 20px; }
a { color:var(--accent); }
.skip { position:absolute; left:8px; top:-60px; z-index:10; padding:8px 12px; background:var(--surface); color:var(--ink); border:1px solid var(--rule); }
.skip:focus { top:8px; outline:2px solid var(--accent); outline-offset:3px; }
main:focus { outline:none; }
.scroll { overflow-x:auto; }
table.idx { width:100%; border-collapse:collapse; background:var(--surface); border:1px solid var(--rule); }
table.idx th, table.idx td { text-align:left; vertical-align:top; padding:10px 12px; border-bottom:1px solid var(--rule); }
table.idx th { font-size:13px; font-weight:600; color:var(--muted); }
.where { color:var(--muted); font-size:14px; }
.badge { display:inline-block; font-size:12.5px; border:1px solid var(--accent); color:var(--accent); padding:3px 8px; border-radius:3px; white-space:nowrap; }
.badge.probable { opacity:.8; } .badge.unresolved, .badge.rejected, .badge.open, .badge.flag { border-color:var(--muted); color:var(--muted); }
.badges .badge { margin:0 4px 4px 0; }
ul.flags { font-size:14px; color:var(--muted); }
.crumbs { font-size:14px; color:var(--muted); margin-bottom:8px; }
.credit { font-size:13px; color:var(--muted); margin-top:28px; max-width:90ch; }
.mv { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:10px 0 22px; }
.mv > div { background:var(--surface); border:1px solid var(--rule); padding:10px 12px; min-width:0; }
.mv h3 { margin:0 0 4px; font-family:var(--sans); font-size:13px; color:var(--muted); font-weight:600; }
.score { min-height:40px; filter:var(--notation); }
.score svg { max-width:100%; height:auto; }
code.pae { display:block; font-family:var(--mono); font-size:12px; color:var(--muted); word-break:break-all; overflow-wrap:anywhere; margin-top:6px; }
.agree { font-size:14px; margin:18px 0 4px; }
details { margin:18px 0; } summary { cursor:pointer; color:var(--accent); }
@media (max-width:700px) { body { font-size:16px; } .mv { grid-template-columns:1fr; } table.idx td { padding:8px; } }
"""

RENDER_JS = f"""<script src="{VEROVIO}" defer></script>
<script>
document.addEventListener('DOMContentLoaded', function() {{
  verovio.module.onRuntimeInitialized = function() {{
    var tk = new verovio.toolkit();
    tk.setOptions({{inputFrom:'pae', scale:32, pageWidth:1400, adjustPageHeight:true, header:'none', footer:'none', breaks:'none'}});
    document.querySelectorAll('.score[data-pae]').forEach(function(el) {{
      try {{ el.innerHTML = tk.renderData(el.dataset.pae, {{}}); }} catch (e) {{ el.textContent = '(could not render)'; }}
      // The container is the named image; the drawing inside it is not read out glyph by glyph.
      el.querySelectorAll('svg').forEach(function(svg) {{ svg.setAttribute('aria-hidden', 'true'); }});
    }});
  }};
}});
</script>"""

LABELS = {"confirmed": "Same music", "probable": "Probable", "unresolved": "Unresolved", "rejected": "Rejected"}
ATTRIBUTION = {"secure": "", "shared": "Work by several composers", "disputed": "Composer disputed", "uncertain": "Attribution uncertain",
               "name-only": "Surname only", "modern-copy": "Attribution from a modern copy", "work-only": "Work identified only"}
PRIOR = {"new": "", "anonymous-record": "Already named in the record", "comparator-record": "Already noted by RISM",
         "title-names-work": "Title already names the work"}
SHOWN = ("confirmed", "probable", "unresolved")
AUTHOR_FILTERS = {"secure": "Composer identified", "disputed": "Disputed", "uncertain": "Uncertain",
                  "name-only": "Surname only", "modern-copy": "Modern copy", "work-only": "Work only",
                  "shared": "Shared", "": "Not assessed"}
PRIOR_FILTERS = {"new": "Not noted", "anonymous-record": "Names composer", "comparator-record": "Cites copy",
                 "title-names-work": "Names work", "": "Not assessed"}
EVIDENCE_FILTERS = {"several": "Two or more movements or numbers", "one": "One movement or number",
                    "none": "No counted incipit", "": "Not scored"}


LARUE_URL = ("https://publish.iupress.indiana.edu/read/a-catalogue-of-18th-century-symphonies/section/"
             "f355e6a5-e030-4b9c-8f04-cd3a6bcfc528#page_")
LARUE_REF = re.compile(r"\blines? \d+(?:-\d+)?, p\. (\d+)")


def prose(text):
    """Escape a note or citation, and turn each reference to LaRue's Thematic Identifier ('line 9922,
    p. 192', 'lines 13497-13498, p. 261') into a link to that page on Manifold, where the catalogue is
    published openly. Only text after the first mention of LaRue is linked."""
    out = html.escape(text)
    k = out.find("LaRue")
    if k < 0:
        return out
    return out[:k] + LARUE_REF.sub(lambda m: f'<a href="{LARUE_URL}{m.group(1)}">{m.group(0)}</a>', out[k:])


def _prefix(label):
    return label.split(" ")[0].rsplit(".", 1)[0]


def movements_matched(lead):
    """How many different movements or numbers agree. RISM numbers a movement's parts 1.2.1, 1.2.2
    (one movement), but some records number movements 1.1.1-1.1.4, so count distinct numbers on the
    anonymous side, or within any one attributed copy, whichever separates them more. Matches of one
    number in two different copies (a trumpet and a cornet part, say) are not two movements."""
    hit = [p for p in lead.get("incipits", []) if p.get("counts")]
    anon = {_prefix(p["incipit"]) for p in hit}
    per_copy = {}
    for p in hit:
        if p.get("match"):
            per_copy.setdefault(p["match"]["source"], set()).add(_prefix(p["match"]["incipit"]))
    return max([len(anon)] + [len(v) for v in per_copy.values()])


def evidence_level(lead):
    if "incipits" not in lead:
        return ""
    if not lead.get("incipits_matched"):
        return "none"
    return "several" if movements_matched(lead) >= 2 else "one"


def page(title, body, crumbs="", depth=0, results=False):
    up = "../" * depth
    extra = '<link rel="stylesheet" href="results.css"><script src="results.js" defer></script>' if results else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><link rel="icon" type="image/svg+xml" href="{up}favicon.svg"><style>{STYLE}</style>{extra}</head>
<body{' class="results-page"' if results else ''}><a class="skip" href="#main">Skip to content</a><div class="wrap">{crumbs.replace('HREF_UP', up)}<main id="main" tabindex="-1">{body}</main>
<footer><p class="credit">Catalogue data and incipits come from <a href="https://rism.online/">RISM</a> (Répertoire International des Sources Musicales), CC BY 4.0. Incipits are rendered with <a href="https://www.verovio.org/">Verovio</a>. Source and data: <a href="{REPO}">{REPO}</a>.</p></footer>
</div></body></html>
"""


def badge(verdict):
    return f'<span class="badge {verdict}">{LABELS[verdict]}</span>'


def badges(lead):
    out = [badge(lead["verdict"])]
    for text in (ATTRIBUTION.get(lead.get("attribution"), ""), PRIOR.get(lead.get("prior"), "")):
        if text:
            out.append(f'<span class="badge flag">{text}</span>')
    return '<span class="badges">' + "".join(out) + "</span>"


def pae_string(p):
    # Repeated bars written out first: Verovio replays an `i` bar with the octave in force at the
    # end of the previous bar (see tools/notation.py).
    return f"@clef:{p['clef']}\n@keysig:{p['keysig']}\n@timesig:{p['timesig']}\n@data:{expand_repeats(p['data'])}"


def score(p, name):
    """One incipit: the container Verovio draws into, named for screen readers, and the Plaine & Easie
    code as its text. `name` says whose incipit it is."""
    label = html.escape(f"Incipit in music notation: {name}")
    return (f'<div class="score" role="img" aria-label="{label}" data-pae="{html.escape(pae_string(p))}"></div>'
            f'<code class="pae">{html.escape(p["data"])}</code>')


def evidence(lead, compact=False):
    inc, hit = lead.get("incipits", []), lead.get("incipits_matched", [])
    copies = len(lead.get("agreeing_manuscripts", lead.get("agreeing_copies", [])))
    if compact:
        if "incipits" not in lead:
            return "Not scored"
        extra = f'<small class="copies">at least {copies} attributed cop{"ies" if copies != 1 else "y"}</small>' if copies else ""
        return f"{len(hit)} of {len(inc)}{extra}"
    return f"{len(hit)} of {len(inc)} encoded incipit{'s' if len(inc) != 1 else ''}"


def matched_work(lead):
    ids = [p["match"]["source"] for p in lead.get("incipits", []) if p.get("match") and p["counts"]]
    best = max(sorted(set(ids)), key=ids.count) if ids else None
    for s in lead.get("sources", []):
        if s["id"] == best:
            return s
    return lead["sources"][0] if lead.get("sources") else None


def pair_caption(p):
    m = p.get("match")
    if not m:
        return "no matching incipit among the attributed copies"
    where = ""
    if m["offset"][1]:
        where = f", starting {m['offset'][1]} pitches into the attributed incipit"
    elif m["offset"][0]:
        where = f", the attributed incipit starting {m['offset'][0]} pitches into this one"
    rv = p.get("review")
    if rv:
        said = {"same": "same music", "different": "different music"}.get(rv["outcome"], rv["outcome"])
        how = "re-read blind" if rv["by"].startswith("blind") else "reviewed by hand"
        return f"{how}: {said}" + (f"; {rv['note']}" if rv.get("note") else "")
    verdict = "" if p["counts"] else " (too short to count)"
    return f"{p['overlap']} of {p['notes']} pitches agree{where}{verdict}"


def record_page(r):
    parts = [f"<h1>{html.escape(r['shelfmark'])}</h1>",
             (f'<p class="lede">Catalogued in RISM as “{html.escape(r["label"])}” by Anonymus when reviewed. '
              f'{html.escape(r["rism_update"])} <a href="{RISM}{r["id"]}">RISM {r["id"]}</a></p>' if r.get("rism_update") else
              f'<p class="lede">Catalogued in RISM as “{html.escape(r["label"])}” by Anonymus. '
              f'<a href="{RISM}{r["id"]}">RISM {r["id"]}</a></p>')]
    for lead in r["leads"]:
        if lead["verdict"] not in SHOWN:
            continue
        heading = html.escape(lead.get("identity") or lead["composer"])
        if lead.get("identity"):
            heading += f" <span class='where'>(RISM heading: {html.escape(lead['composer'])})</span>"
        parts.append(f"<h2>{heading}</h2><p>{badges(lead)}</p><p>{prose(lead['note'])}</p>")
        if lead.get("literature"):
            parts.append(f"<p class='where'>Already identified in print: {prose(lead['literature'])}</p>")
        flags = [f"Already noted in RISM {html.escape(d['source'])}" for d in lead["prior_documentation"]]
        flags += [html.escape(f) for f in lead["attribution_flags"]]
        flags += [f"Anonymous record: {html.escape(f)}" for f in lead.get("anonymous_record_authorship", [])]
        if flags:
            parts.append("<p class='where'>Catalogue flags:</p><ul class='flags'>" + "".join(f"<li>{f}</li>" for f in flags) + "</ul>")
        srcs = "".join(f'<li><a href="{RISM}{s["id"]}">RISM {s["id"]}</a>: {html.escape(s["label"])}</li>' for s in lead["sources"])
        parts.append(f"<p class='where'>Attributed copies compared ({evidence(lead)} match):</p><ul class='where'>{srcs}</ul>")
        for p in lead["incipits"]:
            voice = f" · {html.escape(p['voice'])}" if p.get("voice") else ""
            text = f" · “{html.escape(p['text'])}”" if p.get("text") else ""
            parts.append(f"<p class='agree'><b>{html.escape(p['incipit'])}</b>{voice}{text} "
                         f"<span class='where'>· {pair_caption(p)}</span></p>")
            part = p["incipit"] + (f", {p['voice']}" if p.get("voice") else "")
            left = f"<div><h3>Anonymous copy</h3>{score(p['anon'], f'anonymous copy, {part}')}</div>"
            if p.get("match"):
                m = p["match"]
                mvoice = f" · {html.escape(m['voice'])}" if m.get("voice") else ""
                others = "".join(f"<br>also <a href='{RISM}{w['source']}'>RISM {w['source']}</a> {html.escape(w['source_inc'])}"
                                 for w in p.get("witnesses", [])[:4])
                name = f"{lead['composer'].split(' (')[0]}, RISM {m['source']} {m['incipit']}" + (f", {m['voice']}" if m.get("voice") else "")
                right = (f"<div><h3>{html.escape(lead['composer'].split(' (')[0])} · <a href='{RISM}{m['source']}'>RISM {m['source']}</a> "
                         f"{html.escape(m['incipit'])}{mvoice}</h3>{score(m, name)}<p class='where'>{others[4:] if others else ''}</p></div>")
            else:
                right = "<div><h3>Attributed copies</h3><p class='where'>No encoded incipit matches this one.</p></div>"
            parts.append(f"<div class='mv'>{left}{right}</div>")
    crumbs = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="HREF_UPdocumented.html">Already documented</a> · '
              '<a href="HREF_UPindex.html">Main results</a></nav>' if already_documented(r)
              else '<nav class="crumbs" aria-label="Breadcrumb"><a href="HREF_UPindex.html">Main results</a></nav>')
    # Shelfmarks repeat ("Print", or two works in one volume); the RISM number makes the title unique.
    return page(f"{r['shelfmark']} · RISM {r['id']} · RISM attributions", "".join(parts) + RENDER_JS, crumbs, depth=1)


def already_documented(record):
    """The documented statistic counts confirmed copies by their leading attribution."""
    return record["verdict"] == "confirmed" and record["leads"][0]["prior"] != "new"


def primary_leads(record):
    return [lead for lead in record["leads"] if lead["verdict"] == record["verdict"]]


def filter_group(key, title, options, data, selected=None):
    buttons = []
    for value, label in options.items():
        if key in ("verdict", "genre"):
            count = sum(r[key] == value for r in data)
        else:
            get = evidence_level if key == "evidence" else (lambda lead: lead[key])
            count = sum(any(get(lead) == value for lead in primary_leads(r)) for r in data)
        if not value or not count:
            continue  # nothing to pick; a field with every bubble selected does not constrain rows
        active = selected is None or value in selected
        buttons.append(f'<button type="button" class="chip {value}" data-value="{value}" '
                       f'aria-pressed="{str(active).lower()}">{html.escape(label)} <span class="chip-count">{count}</span></button>')
    return (f'<fieldset data-filter="{key}"><legend>{title}</legend><div class="filter-options">'
            + "".join(buttons) + '<button type="button" class="filter-all">All</button></div></fieldset>')


def date_cell(iso):
    """Day the copy was identified, as an ISO date like fragmentarium's tables; undated rows sort last."""
    if not iso:
        return '<td class="identified" data-sort=""><span class="where">–</span></td>'
    return f'<td class="identified" data-sort="{iso}"><time datetime="{iso}">{iso}</time></td>'


def results_row(r, genre_labels):
    leads = primary_leads(r)
    # Keep one row per anonymous copy. Multiple equally ranked leads retain their own
    # explanations and qualifications; filters must match both fields on the same lead.
    displayed = leads[:1] if r["verdict"] == "rejected" else leads
    composers, statuses, notes, counts = [], [], [], []
    for lead in displayed:
        name = lead.get("identity") or lead["composer"]
        short_name = name.split(" (")[0]
        work = matched_work(lead)
        composers.append(f'<div class="lead-block"><strong title="{html.escape(name)}">{html.escape(short_name)}</strong>'
                         + (f'<span class="work-title">{html.escape(work["label"].split(";")[0])}</span>' if work else "") + '</div>')
        flags = [text for text in (ATTRIBUTION.get(lead["attribution"]), PRIOR.get(lead["prior"]),
                                   "Identified in print" if lead.get("literature") else "") if text]
        prefix = f'<b>{html.escape(short_name.split(",")[0])}:</b> ' if len(displayed) > 1 else ""
        statuses.append('<div class="lead-block">' + (f'<span class="qualification">{prefix}</span>' if prefix and flags else "")
                        + ''.join(f'<span class="qualification">{html.escape(text)}</span>' for text in flags) + '</div>')
        lit = f' <span class="where">In print: {prose(lead["literature"])}</span>' if lead.get("literature") else ""
        notes.append(f'<div class="lead-block">{prefix}{prose(lead["note"])}{lit}</div>')
        counts.append(f'<div class="lead-block">' + (f'<span class="qualification">{prefix}</span>' if prefix else "")
                      + f'{evidence(lead, compact=True)}</div>')
    if len(leads) > len(displayed):
        composers.append(f'<span class="where">+ {len(leads) - 1} other rejected candidates</span>')
        notes.append(f'<details><summary>Other rejected candidates ({len(leads) - 1})</summary><ul>'
                     + ''.join(f'<li><b>{html.escape(x.get("identity") or x["composer"])}</b>: {prose(x["note"])}</li>' for x in leads[1:]) + '</ul></details>')
    lead_filters = html.escape(json.dumps([{"attribution": lead["attribution"], "prior": lead["prior"],
                                            "evidence": evidence_level(lead)} for lead in leads]))
    local = f'r/{r["id"]}.html' if r["verdict"] in SHOWN else RISM + r["id"]
    return (f'<tr data-verdict="{r["verdict"]}" data-genre="{r["genre"]}" data-leads="{lead_filters}">'
            f'<td class="rism-id" data-sort="{r["id"]}"><a href="{RISM}{r["id"]}">{r["id"]}</a></td>'
            f'<td><a class="copy-link" href="{local}">{html.escape(r["shelfmark"])}</a>'
            f'<span class="work-title">{html.escape(r["label"].split(";")[0])}</span></td>'
            f'<td class="genre">{html.escape(genre_labels[r["genre"]])}</td>'
            f'<td>{"".join(composers)}</td>'
            f'<td class="incipit-count">{"".join(counts)}</td>'
            f'<td data-sort="{list(LABELS).index(r["verdict"])}">{badge(r["verdict"])}{"".join(statuses)}</td>'
            + date_cell(r.get("identified", "")) +
            f'<td class="explanation"><div class="note">{"".join(notes)}</div></td></tr>')


def results_section(data, genre_labels):
    available_genres = {slug: label for slug, label in genre_labels.items() if any(r["genre"] == slug for r in data)}
    filters = (filter_group("verdict", "Verdict", LABELS, data, {"confirmed"})
               + filter_group("genre", "Genre", available_genres, data)
               + '<details class="more-filters"><summary>More filters</summary>'
               + filter_group("attribution", "Authorship", AUTHOR_FILTERS, data)
               + filter_group("prior", "RISM record", PRIOR_FILTERS, data)
               + filter_group("evidence", "Evidence", EVIDENCE_FILTERS, data) + '</details>')
    # Newest identifications first; Python's stable sort keeps the verdict/composer order within a day.
    rows = [results_row(r, genre_labels) for r in sorted(data, key=lambda r: r.get("identified", ""), reverse=True)]
    return (
        '<section aria-labelledby="results-title"><div class="results-heading"><h2 id="results-title">Results</h2>'
        '<button type="button" id="reset-filters" hidden>Reset filters</button></div>'
        '<div id="filters" hidden>' + filters + '</div>'
        '<p id="result-count" role="status" aria-live="polite"></p>'
        '<noscript><p>All copies in this table are shown. Enable JavaScript to filter and sort.</p></noscript>'
        '<div class="scroll" role="region" aria-label="Attribution results" tabindex="0">'
        '<table id="results" class="idx sortable"><colgroup><col class="col-id"><col class="col-copy"><col class="col-genre">'
        '<col class="col-match"><col class="col-incipits"><col class="col-verdict"><col class="col-date"><col class="col-note"></colgroup>'
        '<thead><tr><th scope="col" data-col="0" data-type="number">RISM ID</th><th scope="col" data-col="1">Anonymous copy</th>'
        '<th scope="col" data-col="2" title="RISM search category; the matched work may have a different genre">Genre</th><th scope="col" data-col="3">Matches</th>'
        '<th scope="col" title="Reviewed matching openings out of all encoded openings, and how many attributed copies agree">Incipits</th>'
        '<th scope="col" data-col="5" data-type="number">Verdict</th>'
        '<th scope="col" data-col="6" aria-sort="descending" title="Day the match was first recorded as same music or probable">Identified</th>'
        '<th scope="col">Explanation</th></tr></thead><tbody>'
        + "".join(rows) + '</tbody></table></div>'
        '<p id="no-results" hidden>No copies match these filters. Choose another filter or reset the filters.</p></section>')


def build():
    data = json.loads((ROOT / "data" / "attributions.json").read_text())
    genres = json.loads((ROOT / "data" / "genres.json").read_text())
    conc = json.loads((ROOT / "data" / "anonymous_concordances.json").read_text())
    (DOCS / "r").mkdir(parents=True, exist_ok=True)
    for old in (DOCS / "r").glob("*.html"):
        old.unlink()
    genre_labels = {g["slug"]: g["subject"] for g in genres}
    for r in data:
        if r["verdict"] in SHOWN:
            (DOCS / "r" / f"{r['id']}.html").write_text(record_page(r))
    documented_data = [r for r in data if already_documented(r)]
    main_data = [r for r in data if not already_documented(r)]
    shown = [r for r in main_data if r["verdict"] in SHOWN]
    count = {v: sum(1 for r in main_data if r["verdict"] == v) for v in LABELS}
    same = [r["leads"][0] for r in shown if r["verdict"] == "confirmed"]
    new_secure = sum(1 for x in same if x["attribution"] == "secure" and x["prior"] == "new")
    in_print = sum(1 for x in same if x["attribution"] == "secure" and x["prior"] == "new" and x.get("literature"))
    documented = len(documented_data)
    multi = sum(1 for x in same if movements_matched(x) >= 2)
    qualified = sum(1 for x in same if x["prior"] == "new" and x["attribution"] != "secure")
    burn = []
    for g in genres:
        done = [r for r in data if r["genre"] == g["slug"]]
        found = sum(1 for r in done if r["verdict"] in ("confirmed", "probable"))
        status = (f'<span class="badge confirmed">{"sample of " + format(g["searched"], ",") if g.get("searched") else "searched"}</span> '
                  f'<span class="where">{g["run"]}</span>' if g.get("run") else '<span class="badge open">open</span>')
        burn.append(f'<tr><td>{html.escape(g["subject"])}</td><td data-sort="{g["anonymous_with_incipits"]:07d}">{g["anonymous_with_incipits"]:,}</td>'
                    f'<td>{len(done) if g.get("run") else ""}</td><td>{found if g.get("run") else ""}</td><td>{status}</td></tr>')
    body = (
        '<header class="intro"><div class="intro-text"><h1>RISM: naming the anonymous</h1>'
        '<p class="lede">Finding composers for anonymous music by comparing its opening bars '
        'with attributed copies in <a href="https://rism.online/">RISM</a>.</p>'
        f'<p class="summary-line"><strong>{count["confirmed"]} musical matches</strong> with no prior identification found in RISM. '
        f'Also reviewed: {count["probable"]} probable matches, {count["unresolved"]} unresolved copies, '
        f'and {count["rejected"]} copies with rejected leads.</p>'
        f'<p class="summary-line">A further {documented} matched copies are catalogued under Anonymus although RISM already identifies '
        'the music elsewhere: in the copy’s own title or notes, or in another source’s record. '
        'They are not counted above and are listed in a <a href="documented.html">separate table</a>.</p>'
        '<p class="reading-note">A musical match does not settle disputed authorship or establish a new discovery.</p></div>'
        '<ul class="stats">'
        f'<li><strong>{new_secure}</strong><span>Composer identified</span><small>The attributed copies name one composer; no prior link found in RISM'
        + (f'; {in_print} already identified in print' if in_print else '') + '</small></li>'
        f'<li><strong>{qualified}</strong><span>Identified, composer uncertain</span><small>The music matches, but who wrote it is disputed or unclear; each note says why</small></li></ul>'
        '<details class="method"><summary>How to read these results</summary>'
        '<ul><li><b>Incipits</b> are the opening bars encoded in RISM. Counts show matching openings out of all encoded openings; '
        'these may represent movements, sections, or instrumental parts.</li>'
        '<li><b>Same music</b> means a reviewed concordance with an attributed copy. <b>Probable</b> means a likely match; '
        '<b>Unresolved</b> needs more evidence; <b>Rejected</b> means the candidate match did not hold up.</li>'
        '<li><b>Authorship</b> says how settled the composer is. “Composer identified” means the attributed copies name one composer, '
        'with no conflicting attribution found; the other labels (disputed, uncertain, surname only, several composers, modern copy, '
        'work only) say what is unsettled. <b>RISM record</b> says whether the work was already named or linked there. '
        '“Not noted” does not mean unknown to scholars; printed thematic catalogues may already list the copy.</li>'
        f'<li>Of the {count["confirmed"]} matches above, {multi} agree in two or more movements or numbers; {count["confirmed"] - multi} in one. '
        'Automatic matching uses pitch contour, ignoring rhythm; candidates are then reviewed against the incipit notation.</li>'
        '<li>Every incipit of a match not noted in RISM was also re-read blind: a reviewer shown no names, titles or RISM numbers '
        'judged it against up to four candidates, chosen where possible from other music that RISM\'s own search finds starting the same way. '
        'Incipit counts show the reviewed result, which can differ from the automatic one. '
        'Attributions were then checked against composers\' thematic catalogues and other literature where these were reachable.</li></ul>'
        f'<p>Research by Claude; reviewed by Codex. See the <a href="{REPO}/blob/main/METHOD.md">method</a>, '
        f'<a href="{REPO}/blob/main/research/source-check-2026-09-27.md">selected manuscript checks</a> and the '
        f'<a href="{REPO}/blob/main/research/verification-2026-11-29.md">blind re-read and literature check</a>.</p></details></header>'
        + results_section(main_data, genre_labels) +
        "<h2>Search progress</h2>"
        '<p class="lede">Anonymous RISM sources with incipits, by subject heading. Genres with several movements went first '
        'because agreement across them gives stronger evidence.</p>'
        '<div class="scroll"><table class="idx sortable"><thead><tr><th scope="col" data-col="0">Subject</th>'
        '<th scope="col" data-col="1" data-type="number">Anonymous with incipits</th>'
        '<th scope="col">Leads reviewed</th><th scope="col">Found</th><th scope="col">Status</th></tr></thead><tbody>'
        + "".join(burn) + "</tbody></table></div>"
        f'<p class="where">Also: <a href="concordances.html">{sum(1 for c in conc if c["verdict"] in ("same", "probable"))} pairs of anonymous copies</a> '
        f'({sum(1 for c in conc if c["verdict"] in ("same", "probable") and not c.get("already_documented"))} with no prior concordance found in the checked RISM records) '
        'that agree with each other on two or more incipits, reviewed by eye. These group copies of one work without naming its composer.</p>')
    (DOCS / "index.html").write_text(page("RISM: naming the anonymous", body, results=True))
    by_prior = {key: sum(1 for r in documented_data if r["leads"][0]["prior"] == key) for key in PRIOR}
    documented_body = (
        '<header><h1>Already documented</h1>'
        f'<p class="lede">RISM catalogued these {documented} copies under Anonymus, but already identifies the music somewhere '
        'other than the composer field. Our matching reached the same answer, so they confirm the method without being new.</p>'
        f'<ul class="where-recorded"><li><b>{by_prior["title-names-work"]}</b> have a title that already names the work.</li>'
        f'<li><b>{by_prior["anonymous-record"]}</b> name the composer in the copy’s own notes or description.</li>'
        f'<li><b>{by_prior["comparator-record"]}</b> are cited in the record of an attributed copy.</li></ul>'
        '<p class="reading-note">Where the composer field still reads Anonymus, the record may merit an update; these have not been '
        'checked one by one. Existing documentation does not necessarily settle disputed authorship or identify an unknown arranger.</p></header>'
        + results_section(documented_data, genre_labels))
    (DOCS / "documented.html").write_text(page(
        "Already documented · RISM attributions", documented_body,
        '<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Main results</a></nav>', results=True))
    shown_conc = [c for c in conc if c["verdict"] in ("same", "probable")]
    crows = "".join(
        f'<tr><td><a href="{RISM}{c["a"]}">{html.escape(c["a_label"])}</a></td><td><a href="{RISM}{c["b"]}">{html.escape(c["b_label"])}</a></td>'
        f'<td>{"; ".join(html.escape(m["a"].split(" ")[0] + " = " + m["b"].split(" ")[0]) for m in c["incipits"][:6])}</td>'
        f'<td><span class="badge {"confirmed" if c["verdict"] == "same" else "probable"}">{"Same music" if c["verdict"] == "same" else "Probably same music"}</span>'
        f'{" <span class=\"badge flag\">Already linked in RISM</span>" if c.get("already_documented") else ""}'
        f'<br><span class="where">{html.escape(c["note"])}</span></td></tr>' for c in shown_conc)
    (DOCS / "concordances.html").write_text(page(
        "Anonymous concordances · RISM attributions",
        "<h1>Anonymous concordances</h1><p class='lede'>Pairs of anonymous RISM sources whose incipits agree, from the start, "
        "on two or more differently numbered incipits (at least eight pitches each), each pair compared by eye. Each is "
        "probably two copies of one work; naming either copy's composer would name both. Automatic candidates judged "
        "not to be the same music are recorded but not listed.</p>"
        '<div class="scroll"><table class="idx"><thead><tr><th scope="col">Anonymous copy</th><th scope="col">Matches anonymous copy</th>'
        '<th scope="col">Incipits</th><th scope="col">Verdict</th></tr></thead><tbody>'
        + crows + "</tbody></table></div>", '<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">All results</a></nav>'))
    (DOCS / ".nojekyll").write_text("")


if __name__ == "__main__":
    build()
