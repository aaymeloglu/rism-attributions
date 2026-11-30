"""Re-fetch live RISM records for every unreported "new" identification and
report what changed since the cached copy the verdicts were made against.

For each anonymous source with a confirmed/probable lead whose prior is "new":
  - is the main creator still Anonymus?
  - does the live record now mention the composer's surname or the comparator ID
    where the cached copy did not?
  - does any attributed copy the lead compared or cites (matched, witnesses, reviewed pairs, the
    composer's compared copies, RISM numbers in the note) now mention it?

Usage: python3 tools/recheck.py [out.json]
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import context  # noqa: E402
import rism  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cached(url):
    path = os.path.join(rism.CACHE, hashlib.md5(url.encode()).hexdigest() + ".json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None


LIVE = os.path.join(ROOT, ".cache", "rism-live")


def live(url):
    os.makedirs(LIVE, exist_ok=True)
    path = os.path.join(LIVE, hashlib.md5(url.encode()).hexdigest() + ".json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f), None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=rism.HEADERS)
            data = json.load(urllib.request.urlopen(req, timeout=90))
            with open(path, "w") as f:
                json.dump(data, f)
            return data, None
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return None, f"HTTP {e.code}"
            err = f"HTTP {e.code}"
        except Exception as e:  # noqa: BLE001
            err = repr(e)
        time.sleep(3 * (attempt + 1))
    return None, err


def text(src):
    return json.dumps(src, ensure_ascii=False) if src else ""


def changed_fields(old, new):
    if old is None:
        return ["(no cached copy)"]
    keys = sorted(set(old) | set(new))
    return [k for k in keys if json.dumps(old.get(k), sort_keys=True) != json.dumps(new.get(k), sort_keys=True)]


def surname(composer):
    return composer.split(",")[0].strip()


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "recheck.json")
    rows = json.load(open(os.path.join(ROOT, "data", "attributions.json")))
    import csv
    reviewed = defaultdict(set)
    with open(os.path.join(ROOT, "data", "reviewed_incipits.csv")) as f:
        for r in csv.DictReader(f):
            if r["outcome"] == "same" and r["source"]:
                reviewed[(r["anon_id"], r["composer"])].add(r["source"])
    results = []
    fetched = {}

    def get_pair(rid_):
        url = f"{rism.BASE}/sources/{rid_}"
        if rid_ not in fetched:
            fetched[rid_] = (cached(url), *live(url))
            time.sleep(0.3)
        return fetched[rid_]

    for r in rows:
        for lead in r["leads"]:
            if lead["verdict"] not in ("confirmed", "probable") or lead.get("prior") != "new":
                continue
            name = surname(lead.get("identity") or lead["composer"])
            comps = sorted({i["match"]["source"] for i in lead.get("incipits", []) if i.get("match")}
                           | {w["source"] for i in lead.get("incipits", []) for w in i.get("witnesses", []) if w.get("eligible")}
                           | reviewed[(r["id"], lead["composer"])]
                           | {x["id"] for x in lead.get("sources", [])}
                           | (set(re.findall(r"(?<!\d)\d{6,10}(?!\d)", lead.get("note", ""))) - {r["id"]}))
            old, new, err = get_pair(r["id"])
            res = {"id": r["id"], "genre": r["genre"], "composer": lead["composer"],
                   "verdict": lead["verdict"], "attribution": lead.get("attribution"),
                   "comparators": comps, "error": err, "flags": []}
            if err:
                res["flags"].append(f"anon record fetch failed: {err}")
            else:
                cre = rism.creator(new)
                res["live_creator"] = cre
                if "Anonymus" not in cre:
                    res["flags"].append(f"creator now: {cre}")
                pat = re.compile(re.escape(name), re.I)
                if pat.search(text(new)) and not pat.search(text(old)):
                    res["flags"].append(f"anon record now mentions '{name}'")
                for c in comps:
                    if c in text(new) and c not in text(old):
                        res["flags"].append(f"anon record now cites comparator {c}")
                res["anon_changed_fields"] = changed_fields(old, new)
                old_auth = set(context.authorship_notes(old, lead["composer"])) if old else set()
                for n in context.authorship_notes(new, lead["composer"]):
                    if n not in old_auth:
                        res["flags"].append(f"new authorship note on anon: {n[:200]}")
            res["comparator_changed_fields"] = {}
            live_comps, old_comps = [], []
            for c in comps:
                cold, cnew, cerr = get_pair(c)
                if cnew:
                    live_comps.append((c, cnew))
                    res["comparator_changed_fields"][c] = changed_fields(cold, cnew)
                if cold:
                    old_comps.append((c, cold))
                if cerr:
                    res["flags"].append(f"comparator {c} fetch failed: {cerr}")
                    continue
                if r["id"] in text(cnew) and r["id"] not in text(cold):
                    res["flags"].append(f"comparator {c} now cites anon {r['id']}")
            if new:
                old_hits = {h[0] for h in context.prior_documentation(r["id"], old, old_comps)} if old else set()
                for cid, snip in context.prior_documentation(r["id"], new, live_comps):
                    if cid not in old_hits:
                        res["flags"].append(f"comparator {cid} now documents anon (prior_documentation): {snip[:200]}")
            results.append(res)
            print(r["id"], name, "; ".join(res["flags"]) or "unchanged-status", flush=True)

    json.dump(results, open(out_path, "w"), indent=1, ensure_ascii=False)
    n = len(results)
    flagged = [x for x in results if x["flags"]]
    changed = [x for x in results if x.get("anon_changed_fields")]
    from collections import Counter
    fc = Counter(f for x in results for f in x.get("anon_changed_fields", []))
    cc = Counter(f for x in results for v in x.get("comparator_changed_fields", {}).values() for f in v)
    distinct_c = {c for x in results for c in x["comparators"]}
    print(f"\n{n} leads checked ({len({x['id'] for x in results})} anonymous records, {len(distinct_c)} distinct attributed copies); "
          f"{len(flagged)} flagged; {len(changed)} anon records differ from cache")
    print("anon changed fields:", dict(fc))
    print("comparator changed fields:", dict(cc))


if __name__ == "__main__":
    main()
