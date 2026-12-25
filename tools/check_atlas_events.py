#!/usr/bin/env python3
"""site/src/data/atlas-events.json is what the Roots & Routes slice and the Record Atlas give (the input of «What was happening around them»).

    python3 ../tools/check_atlas_events.py [--offline]   (run from site/, as `npm run check:atlas-events`; --offline is what CI does)

With a Record Atlas checkout (RECORD_ATLAS, or the usual folders) it runs the Kit's own `build_atlas_events.py --check`: the file must equal what
the slice and the Atlas's data/mass-death-events.json give, event for event. CI has no Atlas, so there it checks what it can without one: every
event id the slice names (places[].ev) is in the file, the file holds no other id, and each event carries a name, a type and a from/to year.
Rebuild with:  python3 node_modules/@daviddef/archive-kit/kit/tools/build_atlas_events.py --slice ../data/tree-page/atlas-data.json --out src/data/atlas-events.json
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(ROOT, "site")
SLICE = os.path.join(ROOT, "data", "tree-page", "atlas-data.json")
OUT = os.path.join(SITE, "src", "data", "atlas-events.json")
TOOL = os.path.join(SITE, "node_modules", "@daviddef", "archive-kit", "kit", "tools", "build_atlas_events.py")
CANDIDATES = [os.environ.get("RECORD_ATLAS", ""), os.path.expanduser("~/Projects/Family Projects/Record Atlas"),
              os.path.join(os.path.dirname(ROOT), "Record Atlas"),
              "/Volumes/DJ - Crucial - 4TB-SSD/Claude Projects/Family Projects/Record Atlas"]


def main():
    atlas = None if "--offline" in sys.argv[1:] else next((c for c in CANDIDATES if c and os.path.exists(os.path.join(os.path.expanduser(c), "data", "mass-death-events.json"))), None)
    if atlas:
        r = subprocess.run([sys.executable, TOOL, "--slice", SLICE, "--out", OUT, "--atlas", atlas, "--check"], cwd=SITE)
        return r.returncode
    sl = json.load(open(SLICE, encoding="utf-8"))
    have = json.load(open(OUT, encoding="utf-8"))
    want = {i for p in sl["places"] for i in p.get("ev", [])}
    problems = []
    for i in sorted(want - set(have)):
        problems.append("the slice names the event %s and atlas-events.json does not hold it" % i)
    for i in sorted(set(have) - want):
        problems.append("atlas-events.json holds %s and no place in the slice touches it" % i)
    for i, e in sorted(have.items()):
        if not (e.get("name") and e.get("type") and isinstance(e.get("from"), int) and isinstance(e.get("to"), int)):
            problems.append("the event %s lacks a name, a type or a from/to year" % i)
    if problems:
        print("check_atlas_events: FAIL (offline, no Record Atlas checkout)")
        for p in problems:
            print("  - " + p)
        return 1
    print("check_atlas_events: ok, offline: %d events, every one the slice names, none it does not (no Record Atlas checkout to compare their text with)" % len(have))
    return 0


if __name__ == "__main__":
    sys.exit(main())
