#!/usr/bin/env python3
"""Date each person page in the sitemap from that person's own record.

The kit's sitemap tool dates a page by the last commit of its source file. A person page has no source file of its
own, so all eleven hundred carried the date of the last commit to the archive: every page changed, every build.
This runs straight after it. It reads every committed version of people.json, oldest first, and keeps for each
person the date their own record last changed (name, dates, places, relatives, records, notes). A record that
differs from the last commit takes today. Then it rewrites <lastmod> for /people/<slug>/ in dist/sitemap.xml and
leaves every other line alone. CI checks out the full history, which this needs.
"""
import datetime
import hashlib
import json
import pathlib
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
REL = "site/src/data/people.json"
SITEMAP = ROOT / "site" / "dist" / "sitemap.xml"
OWN = ("name", "given", "surname", "sex", "born", "bornText", "died", "diedText", "trade", "events", "birthPlace",
       "deathPlace", "burialPlace", "records", "corrections", "sources", "photos", "registerNote", "registerSources")
KIN = ("parents", "spouses", "children", "siblings")


def digests(text):
    """{slug: hash of what that person's own page says about them}"""
    doc = json.loads(text)
    rows = doc if isinstance(doc, list) else doc.get("people") or []
    out = {}
    for r in rows:
        if not isinstance(r, dict) or not r.get("slug"):
            continue
        seen = {k: r.get(k) or None for k in OWN}
        for k in KIN:
            seen[k] = sorted((str(x.get("slug")), str(x.get("name")), str(x.get("via"))) if isinstance(x, dict)
                             else (str(x), "", "") for x in r.get(k) or [])
        out[r["slug"]] = hashlib.sha1(json.dumps(seen, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    return out


def fold(dates, previous, current, day):
    """Move a person's date to `day` when their digest differs from the version before."""
    for slug, h in current.items():
        if previous.get(slug) != h:
            dates[slug] = day
    return current


def history():
    log = subprocess.run(["git", "log", "--reverse", "--format=%H %cs", "--", REL], cwd=ROOT, capture_output=True,
                         text=True, check=True).stdout.split("\n")
    commits = [line.split(" ", 1) for line in log if line]
    cat = subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        for sha, day in commits:
            cat.stdin.write(f"{sha}:{REL}\n".encode())
            cat.stdin.flush()
            head = cat.stdout.readline().split()
            if len(head) != 3:  # the file was not there in this commit
                continue
            body = cat.stdout.read(int(head[2]) + 1)[:-1]
            yield day, body.decode("utf-8")
    finally:
        cat.stdin.close()
        cat.wait()


def main():
    if not SITEMAP.exists():
        print("sitemap_people: REFUSED: no dist/sitemap.xml to date")
        return 1
    dates, previous, versions = {}, {}, 0
    for day, text in history():
        try:
            current = digests(text)
        except ValueError:
            continue
        previous = fold(dates, previous, current, day)
        versions += 1
    fold(dates, previous, digests((ROOT / REL).read_text(encoding="utf-8")), datetime.date.today().isoformat())
    if not versions:
        print("sitemap_people: no history of people.json (a shallow checkout?); the sitemap is left as it was")
        return 0
    xml = SITEMAP.read_text(encoding="utf-8")
    done = []

    def stamp(m):
        slug = unquote(m.group(2))
        if slug not in dates:
            return m.group(0)
        done.append(dates[slug])
        return f"{m.group(1)}{dates[slug]}</lastmod>"

    xml = re.sub(r"(<loc>[^<]*/people/([^/<]+)/</loc><lastmod>)[^<]*</lastmod>", stamp, xml)
    SITEMAP.write_text(xml, encoding="utf-8")
    print(f"sitemap_people: {len(done)} person pages dated from {versions} versions of their records, "
          f"{len(set(done))} different dates")
    return 0


if __name__ == "__main__":
    sys.exit(main())
