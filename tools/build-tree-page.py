#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Roots & Routes: the tree page for this archive, built from this archive's own committed data.

    python3 tools/build-tree-page.py            # rebuild data/tree-page/ (tree.json, atlas-data.json, roots.html; roots.embed.html went with the /roots/ page, 23 Nov 2026)
    python3 tools/build-tree-page.py --check    # exit 1 if the page is older than the data it was built from

WHERE THE PEOPLE COME FROM. There is no committed GEDCOM (the MyHeritage export carries every living person in full and stays out of the repo). The people are
the ones site/src/data/people.json holds with `living: false`. That file is written by tools/build.py from the tree under the estate's living-people standard v2
(tools/living_v2.py: living = 80 or younger by year, no death or burial recorded, no public-source citation; held out = a possible minor). A living person is
in people.json as a name, a relationship and a town, and NOTHING of hers or his is read here: the filter below drops them before a single field is looked at, and a
held-out person is not in people.json at all. `presumedLiving` is gone from this archive (tools/living_v2.py says why); this builder does not read it.
The non-living people are turned into a small GEDCOM (data/tree-page/people.ged, not committed) and handed to the family-tree-page skill's converter, vendored in
tools/tree-page/ so CI and other sessions do not depend on ~/.claude. The converter then adds its own, stricter floor: nobody with no death recorded and a birth
year in the last 110 years is drawn.

DATES. `born` / `died` are years where the tree gives one. A death written "before ..." is a death with no year (drawn "1809-?"); "after ..." and "alive at ..." are NOT deaths
and are not read as one.

A PLACE OF DEATH AND AN EXACT YEAR ARE STATED ONLY WHERE THE RECORD HAS THEM (family-tree-page 1.7.5). A place of death is people.json `deathPlace` (the death event's own
place), never a burial place, a residence or the birth place. With none, tree.json says `dpu` (and `dpt`, the record's words, where it names a place the map cannot show).
A year the record gives as approximate, doubted, bounded, one of two, from a christening or a burial, or that the archive's own correction disputes (BIRTH_YEAR_UNSURE,
DEATH_YEAR_UNSURE) is written to the GEDCOM as "ABT", so the converter marks it `bye` / `dya` ("c."). `dye` ("?") means only that no year of death is recorded. The same
reading (birth_approx, death_approx) marks the `undrawn` rows.

COLOUR is the Record Atlas surname catalogue's family (scripts/surname_variants.py lookup, read only), and where the catalogue does not hold a surname, the surname
as the archive writes it with typography only folded. This archive keeps no list of spellings: which spellings are one name is the Atlas's to say.

PLACES are resolved through data/tree-page/place_map.json, never guessed. A place string is placed only when (1) data/era-ground.tsv has decided it (every place string
in the data has a row there), (2) the gazetteer this archive already uses (the kit's, data/gazetteer-local.json, data/place-spellings.tsv: tools/build_era.py) holds the
SAME name with an `exact` match, and (3) the Atlas's geo.country_of agrees with the country the string names. A string that is only a country, a state or an island,
one that is several places, or one whose gazetteer answer is a different place is listed in data/tree-page/place-additions.json under `refused`, with the reason, and
the person is drawn at a relative's birth place (said on the page) or not at all. The few decided by hand are in the same file under `places`, each with its reason.

A ROUTE of three or more places is carried whole where the archive records dated arrivals or residences: birth place, each dated arrival/residence in year order, then the
place of death where one is recorded. A stop with no year is never guessed into the order. Otherwise the route is the converter's own (birth, one dated residence, death).
"""
import argparse, datetime, collections, hashlib, io, json, math, os, re, subprocess, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "site", "src", "data")
OUT = os.path.join(ROOT, "data", "tree-page")
TP = os.path.join(ROOT, "tools", "tree-page")
EXT = os.path.join(TP, "painted-lines.ext.html")
HOST = "mazza.defranceski.com"
FOCUS = "I2"   # who the page opens on: Sebastiano Mazza, the grandparent where the four quarters meet (not living; if he is ever not drawn the converter falls back to the best-connected person)
KIT_TOOLS = os.path.join(ROOT, "site", "node_modules", "@daviddef", "archive-kit", "kit", "tools")
ATLAS_CANDIDATES = [os.environ.get("RECORD_ATLAS", ""), os.path.expanduser("~/Projects/Family Projects/Record Atlas"),
                    os.path.join(os.path.dirname(ROOT), "Record Atlas")]
INPUTS = ["people.json"]
INPUT_FILES = [os.path.join(ROOT, "data", n) for n in ("era-ground.tsv", "gazetteer-local.json", "place-spellings.tsv")]

def jl(path): return json.load(io.open(path, encoding="utf-8"))
def run(args):
    print("$", " ".join(os.path.relpath(a, ROOT) if os.path.isabs(a) and a.startswith(ROOT) else a for a in args)); r = subprocess.run(args)
    if r.returncode: sys.exit(r.returncode)
def inputs_hash():
    h = hashlib.sha1()
    for n in INPUTS: h.update(io.open(os.path.join(DATA, n), "rb").read())
    for f in INPUT_FILES: h.update(io.open(f, "rb").read())
    for n in ("tree-views.template.html", "painted-lines.ext.html", "gedcom_to_tree.py", "build_page.py", "build_atlas_data.py", "svg_path_check.py"): h.update(io.open(os.path.join(TP, n), "rb").read())
    h.update(io.open(os.path.abspath(__file__), "rb").read())
    pa = os.path.join(OUT, "place-additions.json")
    if os.path.exists(pa): h.update(io.open(pa, "rb").read())
    return h.hexdigest()[:16]
def atlas_path():
    for c in ATLAS_CANDIDATES:
        if c and os.path.exists(os.path.join(c, "data", "places.json")): return c
    sys.exit("Record Atlas checkout not found (set RECORD_ATLAS)")

def fold(s): return re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()).strip()
def km(a, b, c, d):
    p = math.pi / 180; x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))

# ---------------------------------------------------------------- people.json -> a small GEDCOM
# FULL DATES (bd, dd): this archive's person page prints bornText / diedText as written, e.g. "14 January 1838". Only a string that IS a bare full date
# gets the field: no "c.", "about", "before", no parenthesis or note after it, no month-only or year-only. The string is carried byte for byte.
FULLDATE = re.compile(r"^\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}$")
def est_text(t): return bool(re.match(r"^\s*(c\.|ca\.?|circa|about|abt)\b", t or "", re.I))

# ---------------------------------------------------------------- what a date does NOT support (family-tree-page 1.7.4)
# Is the date, as the record prints it, anything but an exact year: qualified, doubted, bounded or one of two years? Only the words before the first comma or bracket are read
# (what follows is place, hour and citation: «di anni cinquanta» about ...). "12 or 17 August 1839" doubts the day only; "early February 1845" the day only.
APPROX = re.compile(r"\?|\bc\.|\b(ca|circa|about|abt|est|bef|before|aft|after|bet|between|probably|possibly)\b|\b(1[5-9]\d\d|20\d\d)\s*(or|[-–])\s*(1[5-9]\d\d|20\d\d)\b", re.I)
def approx(text): return bool(APPROX.search(re.split(r"[,(]", str(text or ""))[0]))
BAPTISM = re.compile(r"\bbapti[sz]ed\b", re.I)
# A year printed bare that the archive's own text does not support as exact. slug: (the year decided on, words the person's record must still hold, why). A changed record stops the build.
BIRTH_YEAR_UNSURE = {
    "guiseppe-arena":         (1847, "Born 5 March 1860", "the register makes him born 1860; the tree's 1847 is still shown"),
    "antonino-prostamo-1785": (1785, "c. 1781", "the ages in his death and his son's birth act give about 1781"),
    "maria-fragala":          (1789, "so born about 1787", "her age in her son's birth act gives about 1787"),
    "michele-mazza":          (1909, "The age puts his birth about 1906", "the cemetery card gives an age that puts his birth about 1906"),
}
DEATH_YEAR_UNSURE = {
    "teressa-polistena":  (1934, "DIED 5 JANUARY 1933, not 1934", "the death index gives 1933; the tree's 1934 is still shown"),
    "giovanni-mazza-3":   (1971, "a death in 1971 would put that man at 95 or 96", "no death record has been read and the point is open"),
    "francesco-ventrice": (1825, "February 1825 (or 1826)", "one of two years"),
    "antonio-arena-1902":    (1903, "(probable: a death index entry only", "a probable death index entry, certificate not seen"),
    "clementina-arena":   (1903, "(probable: a death index entry only", "a probable death index entry, certificate not seen"),
    "mariano-mazza-1809":    (1887, "(aged eighty; inferred", "that this death act is his is inferred"),
    "antonino-sciacca":   (1867, "the year reads 1867 with some doubt", "the year is doubtfully read"),
    "domenica":           (1872, "HER DEATH IS FOUND, WITH TWO DOUBTS", "the age and the mother's surname disagree"),
}
def record_text(p, rows):
    """Everything the archive says about one dead person that a table entry may rest on: the date texts, the register note, the corrections on the page, and the rows of
    corrections.tsv and documented-additions.tsv that name their slug."""
    return "\n".join([str(p.get(k) or "") for k in ("bornText", "diedText", "registerNote")] + [str(c) for c in p.get("corrections") or []] + rows.get(p.get("slug"), []))
def check_tables(people):
    rows = collections.defaultdict(list)
    for name in ("corrections.tsv", "documented-additions.tsv"):
        for line in io.open(os.path.join(ROOT, "data", name), encoding="utf-8").read().splitlines()[1:]:
            for cell in set(line.split("\t")): rows[cell].append(line)
    by = {p["slug"]: p for p in people}
    for name, table, key in (("BIRTH_YEAR_UNSURE", BIRTH_YEAR_UNSURE, "born"), ("DEATH_YEAR_UNSURE", DEATH_YEAR_UNSURE, "died")):
        for slug, (year, words, _why) in table.items():
            p = by.get(slug)
            if not p or p.get(key) != year or words not in record_text(p, rows):
                sys.exit("%s[%r]: the record no longer reads %s %s with %r; decide the entry again" % (name, slug, key, year, words))
def events_of(p, *whats): return [e for e in p.get("events") or [] if e.get("what") in whats]
def birth_year(p):
    """The year drawn as the birth: people.json `born`, else the year of a text that opens "c." / "about" (as before)."""
    y = p.get("born") if isinstance(p.get("born"), int) else None
    if y is None and est_text(p.get("bornText")):
        m = re.search(r"(1[5-9]\d\d)", p.get("bornText") or ""); y = int(m.group(1)) if m else None
    return y
def birth_approx(p):
    if birth_year(p) is None: return False
    born = events_of(p, "born")
    texts = [p.get("bornText")] + [e.get("date") for e in born]
    if p.get("slug") in BIRTH_YEAR_UNSURE or any(approx(t) or BAPTISM.search(str(t or "")) for t in texts): return True
    if len({e["year"] for e in born if e.get("year")}) > 1: return True          # the tree gives two years of birth
    return not any(e.get("year") for e in born) and any(e.get("year") for e in events_of(p, "christened", "baptised"))   # the year is a christening's
def death_approx(p):
    if not isinstance(p.get("died"), int): return False
    died = events_of(p, "died")
    if p.get("slug") in DEATH_YEAR_UNSURE or any(approx(t) for t in [p.get("diedText")] + [e.get("date") for e in died]): return True
    if len({e["year"] for e in died if e.get("year")}) > 1: return True
    return not any(e.get("year") for e in died) and any(e.get("year") for e in events_of(p, "buried"))                   # the year is a burial's
def after_only(p): return str(p.get("diedText") or "").strip().lower().startswith(("after", "alive"))                  # a year the person outlived: no year of death
def write_ged(people, path):
    ids = {p["id"] for p in people}
    by_id = {p["id"]: p for p in people}
    out = ["0 HEAD", "1 CHAR UTF-8"]
    fams, fam_of_child, fam_of_spouse = {}, {}, collections.defaultdict(list)
    def fam(h, w):
        k = (h or "", w or "")
        if k not in fams: fams[k] = "@F%d@" % (len(fams) + 1)
        return fams[k]
    for p in people:
        par = [r["id"] for r in p.get("parents") or [] if r.get("id") in ids]
        f = next((i for i in par if by_id[i].get("sex") == "M"), None)
        m = next((i for i in par if by_id[i].get("sex") == "F"), None)
        rest = [i for i in par if i not in (f, m)]   # a parent of unrecorded sex takes the place left open, in the order the tree lists them
        if not f and rest: f = rest.pop(0)
        if not m and rest: m = rest.pop(0)
        if f or m: fam_of_child[p["id"]] = fam(f, m)
        for s in p.get("spouses") or []:
            sid = s.get("id")
            if sid not in ids: continue
            a, b = sorted((p["id"], sid))   # one family per couple, whichever of the two lists the other
            if (by_id[a].get("sex") == "F" and by_id[b].get("sex") != "F") or (by_id[b].get("sex") == "M" and by_id[a].get("sex") != "M"): a, b = b, a
            k = fam(a, b)
            if k not in fam_of_spouse[p["id"]]: fam_of_spouse[p["id"]].append(k)
    for p in people:
        out += ["0 %s INDI" % p["id"], "1 NAME %s /%s/" % (p.get("given") or "", p.get("surname") or "")]
        if p.get("sex") in ("M", "F"): out.append("1 SEX %s" % p["sex"])
        yb = birth_year(p)
        if yb or p.get("birthPlace"):
            out.append("1 BIRT")
            if yb: out.append("2 DATE %s%s" % ("ABT " if birth_approx(p) else "", yb))   # a bare year looks exact to the converter
            if p.get("birthPlace"): out.append("2 PLAC %s" % p["birthPlace"])
        yd = p.get("died") if isinstance(p.get("died"), int) else None
        before = (p.get("diedText") or "").lower().startswith("before")
        if yd or p.get("deathPlace") or before:
            out.append("1 DEAT")
            if yd: out.append("2 DATE %s%s" % ("ABT " if death_approx(p) else "", yd))
            if p.get("deathPlace"): out.append("2 PLAC %s" % p["deathPlace"])
        elif p.get("burialPlace"):
            out += ["1 BURI", "2 PLAC %s" % p["burialPlace"]]                    # the converter never reads a burial place as a place of death
        for e in p.get("events") or []:
            if e.get("what") in ("lived", "arrival") and e.get("place"):
                out += ["1 RESI"] + (["2 DATE %s%s" % ("ABT " if approx(e.get("date")) else "", e["year"])] if e.get("year") else []) + ["2 PLAC %s" % e["place"]]
        if p["id"] in fam_of_child: out.append("1 FAMC %s" % fam_of_child[p["id"]])
        for fx in fam_of_spouse.get(p["id"], []): out.append("1 FAMS %s" % fx)
    for (h, w), fx in fams.items():
        out.append("0 %s FAM" % fx)
        if h: out.append("1 HUSB %s" % h)
        if w: out.append("1 WIFE %s" % w)
        for cid, f in fam_of_child.items():
            if f == fx: out.append("1 CHIL %s" % cid)
    out.append("0 TRLR")
    io.open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")

# ---------------------------------------------------------------- places
def head_of(s):
    s = re.sub(r"\([^)]*\)", "", s.split(",")[0]).strip()
    return s

def seed_place_map(atlas, strings):
    """Place every string the people carry, or say why not (tree.report.json, place-additions.json `refused`). See the module docstring for the three conditions."""
    sys.path.insert(0, os.path.join(atlas, "scripts")); import geo
    sys.path.insert(0, KIT_TOOLS); sys.path.insert(0, os.path.join(ROOT, "tools")); import build_era
    rows, gaz, fixes = build_era.ground(), build_era.gazetteer(), build_era.spellings()
    cj = jl(os.path.join(atlas, "data", "countries.json"))["countries"]
    pj = jl(os.path.join(atlas, "data", "places.json"))["places"]
    byname = collections.defaultdict(list)
    for x in pj:
        for nm in [x["name"]] + [n["n"].split(",")[0] for n in x.get("names", [])]: byname[fold(nm)].append(x)
    country_names = {fold(v.get("name", "")): k for k, v in cj.items()}
    add = jl(os.path.join(OUT, "place-additions.json")) if os.path.exists(os.path.join(OUT, "place-additions.json")) else {"places": {}, "refused": {}}
    pm, report = {}, {"from_gazetteer": 0, "from_additions": 0, "refused": {}, "unplaced": {}}
    for raw in sorted(strings):
        if raw in add["places"]:
            pm[raw] = add["places"][raw]; report["from_additions"] += 1; continue
        if raw in add.get("refused", {}):
            report["refused"][raw] = add["refused"][raw]; continue
        if raw not in rows:
            report["unplaced"][raw] = "no row in data/era-ground.tsv"; continue
        hit = build_era.locate(raw, gaz, fixes, rows)
        if not hit or hit.get("conf") != "exact" or not isinstance(hit.get("lat"), (int, float)):
            report["unplaced"][raw] = "the gazetteer has no exact answer (%s)" % ((hit or {}).get("conf") or "none"); continue
        h = head_of(raw); h = head_of(fixes.get(raw, raw)) if raw in fixes else h
        mh = head_of(hit.get("matched", ""))
        if fold(h) != fold(mh) and fold(h) not in fold(hit.get("matched", "")):
            report["unplaced"][raw] = "the gazetteer answers with a different place (%s)" % hit.get("matched", "")[:60]; continue
        lat, lon = float(hit["lat"]), float(hit["lon"])
        iso = geo.country_of(lat, lon)
        last = fold(raw.split(",")[-1])
        if not iso or (last in country_names and country_names[last] != iso):
            report["unplaced"][raw] = "the point's country (%s) is not the one the string names" % iso; continue
        name = h
        near = next((x for x in byname.get(fold(name), []) if x.get("country") == iso and km(lat, lon, x["lat"], x["lon"]) <= 15), None)
        pm[raw] = {"name": name, "lat": lat, "lon": lon, "country": cj.get(iso, {}).get("name", iso), "iso": iso, "atlas_id": near["id"] if near else None,
                   "how": "data/era-ground.tsv has a row; the archive's gazetteer holds this name (exact: %s); country by the Atlas's geo.country_of" % hit.get("matched", "")[:70]}
        report["from_gazetteer"] += 1
    io.open(os.path.join(OUT, "place_map.json"), "w", encoding="utf-8").write(json.dumps(pm, indent=1, ensure_ascii=False))
    print("place_map: %d placed (%d from the gazetteer, %d decided by hand), %d refused, %d not placed" % (
        len(pm), report["from_gazetteer"], report["from_additions"], len(report["refused"]), len(report["unplaced"])))
    return report

def surname_family_lookup(atlas):
    """Read-only: the Atlas surname catalogue's family for a surname form, or None."""
    sys.path.insert(0, os.path.join(atlas, "scripts")); import surname_variants as sv
    cat = sv.load(os.path.join(atlas, "data", "surname-families.json"))
    def look(sur):
        r = sv.lookup(cat, sur) if sur else None
        return (r[0]["id"], r[0]["name"]) if r and r[2] == "member" else None
    return look

def build(a):
    os.makedirs(OUT, exist_ok=True)
    allp = jl(os.path.join(DATA, "people.json"))
    people = [p for p in allp if p.get("living") is False]          # living people are never looked at
    held = len(allp) - len(people) - sum(1 for p in allp if p.get("living") is True)
    assert held == 0, "people.json carries a person who is neither living nor not living"
    check_tables(people)
    ged = os.path.join(OUT, "people.ged"); write_ged(people, ged)
    slugs = {p["id"].strip("@"): p["slug"] for p in people}
    io.open(os.path.join(OUT, "slugs.json"), "w", encoding="utf-8").write(json.dumps(slugs, ensure_ascii=False))
    strings = set()
    for p in people:
        for k in ("birthPlace", "deathPlace", "burialPlace"):
            if p.get(k): strings.add(p[k])
        for e in p.get("events") or []:
            if e.get("what") in ("lived", "arrival") and e.get("place"): strings.add(e["place"])
    atlas = atlas_path(); prep = seed_place_map(atlas, strings)
    tree, pm = os.path.join(OUT, "tree.json"), os.path.join(OUT, "place_map.json")
    cmd = [sys.executable, os.path.join(TP, "gedcom_to_tree.py"), ged, "--out", tree, "--place-map", pm, "--atlas", atlas, "--living", "omit",
           "--lines", "8", "--focus", FOCUS, "--slugs", os.path.join(OUT, "slugs.json"), "--title", "Roots & Routes",
           "--subtitle", "Explore the family tree ten ways: by generation, place, era and relationship. Click anyone and every view follows."]
    run(cmd)
    t = jl(tree)
    src = {p["id"].strip("@"): p for p in people}
    # colour: the Atlas catalogue's family for the surname; where it holds none, the surname as written with typography folded
    look = surname_family_lookup(atlas)
    def fam_key(p):
        sur = p.get("sur") or ""
        r = look(sur)
        return (r[0], r[1], True) if r else ("~" + fold(sur).replace(" ", ""), sur, False)
    keyed = {p["id"]: fam_key(p) for p in t["people"]}
    cnt = collections.Counter(k[0] for k in keyed.values() if k[0] != "~")   # a person with no surname shares the last colour
    order = [k for k, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))][:7]
    label = {}
    for k in keyed.values(): label.setdefault(k[0], k[1])
    for p in t["people"]:
        k = keyed[p["id"]]
        p["line"] = order.index(k[0]) if k[0] in order else 7
        if k[2]: p["sk"] = k[0]
        p["page"] = "/people/%s/" % slugs[p["id"]] if p["id"] in slugs else None
        if p["page"] is None: p.pop("page")
        s = src.get(p["id"]) or {}
        # `bye` / `dya` / `dye`, `dp`, `dpu` and `dpt` are the converter's, from the dates and places write_ged gave it: nothing here changes them
        # `src` is built from `people` (living is False only), and the converter has already dropped anyone it would not draw, so a living person never reaches here.
        if s.get("living") is False:
            if FULLDATE.match(s.get("bornText") or "") and not birth_approx(s): p["bd"] = s["bornText"]
            if FULLDATE.match(s.get("diedText") or "") and not death_approx(s): p["dd"] = s["diedText"]
            # CORRECTIONS COUNT (cx): how many register readings the person page says disagree with the tree ("N readings", the block under «A register contradicts what is
            # written above»). people.json `corrections` is that list, so the number cannot drift from the page. A count only, never the text. Absent when 0; never for a living person.
            if s.get("corrections"): p["cx"] = len(s["corrections"])
    t["lines"] = [{"sur": label[k], "host": HOST} for k in order] + [{"sur": "Other", "host": HOST}]
    t["meta"].update({"rowLabel": "Family line", "lineLabel": "Family line"})
    drop_conflicts(t, tree)
    add_routes(t, people)
    extras = canvas_extras(t, allp, people, slugs)
    io.open(tree, "w", encoding="utf-8").write(json.dumps(t, ensure_ascii=False, separators=(",", ":")))
    rep_path = os.path.join(OUT, "tree.report.json"); rep = jl(rep_path)
    rep["places"] = prep
    rep["people_json"] = {"in_file": len(allp), "living_not_read": len(allp) - len(people), "not_living_read": len(people)}
    rep["canvas_extras"] = extras
    rep["catalogue"] = {"people_coloured_by_a_catalogued_family": sum(1 for k in keyed.values() if k[2]), "catalogue_families_present": sorted(k for k in cnt if not k.startswith("~")), "colours": [{"name": label[k], "from_catalogue": not k.startswith("~"), "people": cnt[k]} for k in order]}
    io.open(rep_path, "w", encoding="utf-8").write(json.dumps(rep, indent=1, ensure_ascii=False))

# ---------------------------------------------------------------- everyone this archive publishes, for the Atlas Tree Canvas (17 Nov 2026)
# David's instruction (17 Nov): "if it's in the archive it must be shown in the canvas". The Roots & Routes maps cannot draw a person with no year or no place, so the people
# the maps skip reach the canvas two ways, and the split is David's («split by evidence», 17 Nov):
#   (1) UNDRAWN, in the public tree.json (embedded in /roots/): a person with a RECORDED DEATH, or a birth in 1916 or earlier. They carry their details (given, sur, by, dy,
#       parents, spouses, children) as unplaced cards. Their pages are public and indexed already, and nothing here is about a person who may be living.
#   (2) living-nodes.json, UNSERVED (data/tree-page/, never copied into site/): the 132 people the build holds as living, and every published person with no death recorded who is
#       born in 1917 or later or has no birth year at all (the converter's floor holds those as possibly living). NAME AND FAMILY ONLY: no year, no place, no occupation, no
#       source. David's 15 Nov decision, unchanged: /roots/ is indexed and embeds tree.json, so a name that reached it would become searchable; the Tree Canvas reads this file from
#       a local clone (scripts/fetch_corpus.py LIVING_FILES), never over the network. What the file buys is NON-INDEXABILITY, not secrecy: every name in it is already on that
#       person's own page. A person the archive does not name anywhere (the held-out possible minors) is not in people.json and so is in neither.
LIVING_BANNED = ("by", "dy", "bye", "dya", "dye", "bp", "dp", "dpu", "dpt", "route", "occ", "born", "died", "place", "birthPlace", "deathPlace", "srcs", "sources", "grade")
def canvas_extras(t, allp, people, slugs):
    drawn = {p["id"] for p in t["people"]}
    conflict = {c["id"] for c in jl(os.path.join(OUT, "tree.report.json")).get("conflicts", [])}
    bare = lambda i: (i or "").strip("@")
    sx = {"M": "m", "F": "f"}
    def yr(v): return v if isinstance(v, int) else None
    dead_not_drawn = [p for p in people if bare(p["id"]) not in drawn]
    def detailed(p):
        dt = str(p.get("diedText") or "").strip().lower()
        if str(p.get("died") or "").strip() or (dt and not dt.startswith(("after", "alive"))): return True   # a death is recorded ("before ..." is one; "after ..." and "alive at ..." are not)
        b = yr(p.get("born")); return b is not None and b <= 1916
    A = [p for p in dead_not_drawn if detailed(p)]
    B = [p for p in dead_not_drawn if not detailed(p)] + [p for p in allp if p.get("living") is True]
    aid = {bare(p["id"]) for p in A}; bid = {bare(p["id"]) for p in B}
    public = drawn | aid
    def role(refs, ok):
        f = next((bare(r["id"]) for r in refs if r.get("sex") == "M" and bare(r["id"]) in ok), None)
        m = next((bare(r["id"]) for r in refs if r.get("sex") == "F" and bare(r["id"]) in ok), None)
        return f, m
    sexof = {bare(p["id"]): p.get("sex") for p in allp}
    def kin(p, ok):
        refs = [{"id": r.get("id"), "sex": sexof.get(bare(r.get("id")))} for r in p.get("parents") or []]
        f, m = role(refs, ok)
        return f, m, [bare(r["id"]) for r in p.get("spouses") or [] if bare(r.get("id")) in ok], [bare(r["id"]) for r in p.get("children") or [] if bare(r.get("id")) in ok]
    und = []
    for p in sorted(A, key=lambda p: (p.get("surname") or "", p.get("given") or "", p["id"])):
        i = bare(p["id"]); f, m, sp, kids = kin(p, public)
        bad = i in conflict                      # a death before the birth, or over 110 years after it: not one life, so no dates are carried
        by = None if bad else yr(p.get("born")); dy = None if bad else yr(p.get("died"))
        e = {"id": i, "name": ((p.get("given") or "") + " " + (p.get("surname") or "")).strip(), "href": "/people/%s/" % p["slug"],
             "b": by, "place": p.get("birthPlace") or None, "why": "year" if by is None else "place",          # `b` and `place` are of the BIRTH only
             "given": p.get("given") or "", "sur": p.get("surname") or "", "sex": sx.get(p.get("sex"), "u"), "by": by, "dy": dy,
             "father": f, "mother": m, "spouse": sp, "kids": kids}
        if by is not None and birth_approx(p): e["bye"] = True
        if dy is not None and after_only(p): e["dye"] = True
        elif dy is not None and death_approx(p): e["dya"] = True
        und.append(e)
    t["undrawn"] = und
    ok_all = public | bid
    nodes = []
    def stub(p):                                # a stand-in record: no given name or no surname, or the entry says so in its name
        nm = ((p.get("given") or "") + " " + (p.get("surname") or "")).strip().lower()
        if p.get("living") is True: return False     # a living person with no surname recorded is a person, not a stand-in
        return (not (p.get("given") or "").strip()) or (not (p.get("surname") or "").strip()) or bool(re.search(r"unknow|placeholder|\b(wife|husband)\b", nm))
    for p in sorted(B, key=lambda p: (p.get("surname") or "", p.get("given") or "", p["id"])):
        i = bare(p["id"]); f, m, sp, kids = kin(p, ok_all)
        lv = p.get("living") is True
        e = {"id": i, "name": ((p.get("given") or "") + " " + (p.get("surname") or "")).strip(), "sex": sx.get(p.get("sex"), "u"), "given": p.get("given") or "",
             "sur": p.get("surname") or "", "why": "year", "father": f, "mother": m, "spouse": sp, "kids": kids, "living": lv}
        if not lv: e["href"] = "/people/%s/" % p["slug"]       # a living person has no page link; the dead and the not-yet-known have theirs
        if stub(p): e["placeholder"] = True
        nodes.append(e)
    for n in nodes:
        assert not any(n.get(k) not in (None, "", [], {}) for k in LIVING_BANNED), "a name-only card carries a forbidden field"
        assert n["id"] not in drawn and n["id"] not in aid, "a name-only card is also drawn"
    byid = {bare(p["id"]): p for p in allp}
    for q in t["people"]:                         # the drawn stand-ins too, so the canvas can mark every one
        if stub(byid[q["id"]]): q["placeholder"] = True
    t["undrawn"] = und + nodes
    t.setdefault("meta", {})["livingNames"] = "name-and-family-only"      # the 132 living cards in undrawn carry a name and family links and nothing else (as Booyzen does)                  # David, 17 Nov 2026: everyone the archive registers is in tree.json. This reverses his 15 Nov rule for the 132 living and the 213 with no death recorded.
    nliv = sum(1 for n in nodes if n["living"])
    ex = {"undrawn_detailed": len(und), "undrawn_without_dates_conflict": sum(1 for u in und if u["by"] is None and u["dy"] is None), "name_only_cards": len(nodes),
          "living": nliv, "no_death_recent_or_undated": len(nodes) - nliv, "placeholders": sum(1 for n in nodes if n.get("placeholder")) + sum(1 for q in t["people"] if q.get("placeholder"))}
    print("canvas extras: %d undrawn people with details and %d name-and-family cards (%d living) in tree.json" % (len(und), len(nodes), nliv))
    return ex

def drop_conflicts(t, tree):
    """A person whose recorded death comes before their birth, or more than 110 years after it, is not one life. They are not drawn, they are named in tree.report.json (conflicts)
    for the research to settle, and every relation to them is removed so the page stays symmetric."""
    bad = {p["id"] for p in t["people"] if p.get("dy") is not None and not 0 <= p["dy"] - p["by"] <= 110}
    rep_path = os.path.splitext(tree)[0] + ".report.json"; rep = jl(rep_path)
    rep["conflicts"] = [{"id": p["id"], "slug": p.get("slug"), "born": p["by"], "died": p["dy"]} for p in t["people"] if p["id"] in bad]
    io.open(rep_path, "w", encoding="utf-8").write(json.dumps(rep, indent=1, ensure_ascii=False))
    if not bad: return
    t["people"] = [p for p in t["people"] if p["id"] not in bad]
    for p in t["people"]:
        for k in ("father", "mother"):
            if p.get(k) in bad: p[k] = None
        p["spouse"] = [x for x in p["spouse"] if x not in bad]; p["kids"] = [x for x in p["kids"] if x not in bad]
    if t.get("focus") in bad: t["focus"] = t["people"][0]["id"]
    print("conflicts: %d people whose death is before their birth are not one life (died before born, or over 110 years) and are not drawn" % len(bad))

def add_routes(t, people):
    """A route of three or more places, where every stop between birth and death is a dated arrival or residence the archive records, in year order. It ends at the place of
    death only where one is drawn. A stop is [place, year, year is approximate, 1 = recorded there that year (a residence: «arrived by»; an arrival is the arrival itself)]."""
    by = {p["id"].strip("@"): p for p in people}
    pm = jl(os.path.join(OUT, "place_map.json"))
    ok = lambda k: pm.get(k) and pm[k].get("lat") is not None and pm[k].get("name")
    n = 0
    for p in t["people"]:
        src = by.get(p["id"])
        if not src: continue
        mid = [e for e in src.get("events") or [] if e.get("what") in ("lived", "arrival") and e.get("place")]
        if not mid or any(not e.get("year") for e in mid) or any(not ok(e["place"]) for e in mid): continue
        mid.sort(key=lambda e: e["year"])
        stops = [[p["bp"], None, 0]]
        for e in mid:
            nm = pm[e["place"]]["name"]; c = 1 if approx(e.get("date")) else 0
            if nm != stops[-1][0]: stops.append([nm, int(e["year"]), c, 1 if e["what"] == "lived" and not c else 0])
        if p["dp"] and p["dp"] != stops[-1][0]: stops.append([p["dp"], None, 0, 0])
        if len({s[0] for s in stops}) < 3: continue
        if any(b[1] is not None and a[1] is not None and b[1] < a[1] for a, b in zip(stops, stops[1:])): continue
        p["route"] = stops; n += 1
    print("routes: %d people carry a whole route" % n)

def write_roots_links(tree):
    """site/public/roots-links.json: the people Roots & Routes DRAWS (one id each). A person page in story mode offers 'Where they lived' only for those."""
    ids = sorted(p["id"] for p in jl(tree)["people"])
    out = {"note": "The people Roots & Routes draws, by person id. Made by tools/build-tree-page.py; do not edit by hand.", "people": ids}
    io.open(os.path.join(ROOT, "site", "public", "roots-links.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print("roots-links: %d people" % len(ids))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        try: have = jl(os.path.join(OUT, "tree.json"))["meta"]["inputs"]
        except Exception: print("tree page: not built yet. python3 tools/build-tree-page.py"); sys.exit(1)
        if have != inputs_hash(): print("tree page is STALE: the people, place decisions or builder changed since it was built.\n  python3 tools/build-tree-page.py"); sys.exit(1)
        print("tree page is current"); return
    build(a)
    tree = os.path.join(OUT, "tree.json"); pm = os.path.join(OUT, "place_map.json"); ad = os.path.join(OUT, "atlas-data.json"); page = os.path.join(OUT, "roots.html")
    run([sys.executable, os.path.join(TP, "build_atlas_data.py"), "--atlas", atlas_path(), "--tree", tree, "--place-map", pm, "--out", ad])
    t = jl(tree); t["meta"]["inputs"] = inputs_hash()
    io.open(tree, "w", encoding="utf-8").write(json.dumps(t, ensure_ascii=False, separators=(",", ":")))
    write_roots_links(tree)
    tpl = os.path.join(TP, "tree-views.template.html")
    run([sys.executable, os.path.join(TP, "build_page.py"), "--template", tpl, "--tree", tree, "--atlas-data", ad, "--out", page, "--ext", EXT])
    run([sys.executable, os.path.join(TP, "check_tree_page.py"), "--tree", tree, "--atlas-data", ad, "--page", page])

if __name__ == "__main__": main()
