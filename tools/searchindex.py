#!/usr/bin/env python3
"""One flat index over every page this archive builds.

Built from the rendered HTML rather than from the data files, for two reasons:
the narrative pages carry prose that exists in no JSON, and a page that
noindexes itself can be skipped here by reading the same tag a search engine
would read — so the index can never disagree with the archive's own privacy
rule.

Runs after a build and writes into site/public, so the NEXT build ships it.
A brand new page is therefore missed on its first build and caught on the
second; the deploy runs build, index, build.

Diacritics are folded both ways, so Blazevic finds Blažević and Scilla finds
Scilla however it is typed.
"""
import json, os, re, unicodedata, html
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ARCHIVE_OUT beats the default, as in every kit tool (kit/tools/outdir.py): an isolated
# build lives in site/$ARCHIVE_OUT, and this step read site/dist regardless, so a session
# building somewhere of its own derived its index from whoever last built the shared
# directory. The default is still dist, which CI uploads.
DIST = os.path.join(ROOT, "site", os.environ.get("ARCHIVE_OUT") or "dist")
OUT = os.path.join(ROOT, "site", "public", "searchindex.json")

NOINDEX = re.compile(r'name=["\']robots["\'][^>]*noindex', re.I)
TITLE = re.compile(r"<title>(.*?)</title>", re.S | re.I)
DESC = re.compile(r'<meta name="description" content="(.*?)"', re.S | re.I)
STRIP = re.compile(r"<(script|style|nav|header|footer)[^>]*>.*?</\1>", re.S | re.I)
# The kit's "at the time" note (a span.era-note: the Record Atlas's regime label and, since the rulers were switched on, a monarch's
# name) is context about the ground and is not the page's own text: a search for «Umberto» or «Two Sicilies» must not find a
# person page because of it. Its children are spans and one link, never a nested note.
ERA_NOTE = re.compile(r'<span class="era-note"[^>]*>(?:<span[^>]*>.*?</span>|<a[^>]*>.*?</a>|\s)*</span>', re.S | re.I)
TAGS = re.compile(r"<[^>]+>")
# The page itself. The header's search box suggests four town names, so indexing the whole document made every page match them.
MAIN = re.compile(r"<main\b[^>]*>(.*)</main>", re.S | re.I)
WS = re.compile(r"\s+")


# One fold, shared with the search box and the other six archives.
sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "site", "node_modules", "@daviddef", "archive-kit", "kit", "tools"))
import searchkit  # noqa: E402

fold = searchkit.fold


def kind(path):
    if path.startswith("/people/"):
        return "Person"
    if path.startswith("/places/") or path.startswith("/place/"):
        return "Place"
    if path.startswith("/documents") or path.startswith("/gallery") or path.startswith("/register"):
        return "Record"
    if path.startswith("/corrections"):
        return "Correction"
    return "Page"


rows, skipped = [], 0
for dp, _, fns in os.walk(DIST):
    if "index.html" not in fns:
        continue
    src = os.path.join(dp, "index.html")
    raw = open(src, encoding="utf-8", errors="ignore").read()
    if NOINDEX.search(raw[:4000]) or 'http-equiv="refresh"' in raw[:400]:
        skipped += 1
        continue
    rel = os.path.relpath(dp, DIST).replace(os.sep, "/")
    path = "/" if rel == "." else f"/{rel}/"

    t = TITLE.search(raw)
    title = html.unescape(WS.sub(" ", TAGS.sub("", t.group(1)))).strip() if t else path
    title = re.sub(r"\s*[—·|]\s*The .*Archive\s*$", "", title).strip() or path

    d = DESC.search(raw)
    sub = html.unescape(WS.sub(" ", d.group(1))).strip()[:120] if d else ""

    m = MAIN.search(raw)
    body = TAGS.sub(" ", STRIP.sub(" ", ERA_NOTE.sub(" ", m.group(1) if m else raw)))
    body = WS.sub(" ", html.unescape(body)).strip()[:2600]

    rows.append(searchkit.row(kind(path), title, sub, path, body))

rows.sort(key=lambda r: (r["k"], r["t"]))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(rows, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"searchindex: {len(rows)} rows, {skipped} withheld -> site/public/searchindex.json")
