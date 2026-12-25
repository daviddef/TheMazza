# -*- coding: utf-8 -*-
"""Mazza's adapter for the Archive Kit's tools/build_looked.py («Where we have looked», the #looked section of a person page).

    python3 site/node_modules/@daviddef/archive-kit/kit/tools/build_looked.py --root . --adapter tools/looked_adapter.py     (needs the Record Atlas checkout, read-only)

What it reads: site/src/data/searched.json (a list; each row {key, source, scope, result, status, outcome, when, url, tags[]}), site/src/data/people.json
(places from birthPlace, deathPlace, burialPlace and every event), site/src/data/families.json (the surname families), data/tree-page/atlas-data.json
and place_map.json (the Atlas volumes by place), and private/living.json (git-ignored, names only, never published and NOT an input the build hashes:
read here only to refuse a register row whose text names a living person).

Outcome words. Mazza's `outcome` says how far a row got (done, part, found, outstanding, not-yet, blocked), not whether a name turned up, so the verdict
is read from the row as follows and anything else is not shown, rather than guessed:
  found                       -> yield
  part (outcome), or a `done` row whose status is `part`  -> partial   (read in part; never drawn as an absence)
  blocked / wall              -> blocked
  outstanding / not-yet       -> pending
  done, status done           -> nothing when the result opens with a plain NIL («NIL», «No Mazza…», «None», «Negative», «Not found», «Nothing»);
                                 yield when it opens with FOUND; otherwise not shown (a result like «NOT A NIL» or «No. It is 14 pieces» must not become a nil)
  correction / superseded     -> not a search, not shown
Place tags. Mazza's register tags are surnames only. The place a row was searched at is stated in its SOURCE LINE («Antenati — Giarre, Matrimoni 1866»),
so the adapter adds a place tag when a place that Mazza's own people records hold (a comma-separated part of a birth, death, burial or event place) appears
there as a whole word. Only the source line is read, never the scope or the result, and regions and countries (Calabria, Sicily, Queensland, Italy…) are not
places for this purpose.

«nothing» is only ever drawn as «looked, nothing found» where the Atlas catalogue's `cover` would exit 0 for the spellings the row itself names; otherwise
the Kit draws it «not under every spelling» or «unknown».
"""
import io, json, os, re, unicodedata

OUT = "site/src/data/looked.json"
INPUTS = ["site/src/data/searched.json", "site/src/data/people.json", "site/src/data/families.json",
          "data/tree-page/atlas-data.json", "data/tree-page/place_map.json"]
PLACE_ALIAS = {}
NOT_WANTED = ()

# regions, states and countries: a place string holds them, but a row «at Calabria» is not a search at one place
_BROAD = {_f for _f in ("Calabria", "Sicily", "Italy", "Australia", "Queensland", "Argentina", "New South Wales", "Victoria", "Western Australia", "New Jersey",
                        "United States", "Liguria", "Lombardy", "New York", "England", "Scotland", "Wales", "Ireland", "Tasmania", "South Australia")
          for _f in [re.sub(r"[^a-z0-9]", "", _f.lower())]}
_NIL = re.compile(r"^\W*(nil\b|no\s+[a-zà-ÿ'`’]|none\b|negative\b|not found\b|nothing\b)", re.I)
_FOUND = re.compile(r"^\W*found\b", re.I)


def _jl(root, rel):
    with io.open(os.path.join(root, rel), encoding="utf-8") as fh:
        return json.load(fh)


def _fold(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())


def place_names(people):
    """every comma-separated part of every place string the people records hold (house numbers removed), minus regions and countries"""
    out = {}
    for p in people:
        for s in p["places"]:
            for part in str(s).split(","):
                part = re.sub(r"\d+", "", part).strip()
                if part and _fold(part) not in _BROAD and len(_fold(part)) >= 4:
                    out[_fold(part)] = part
    return out


def _words(s):
    """case and accents folded, everything that is not a letter or digit a single space, one space at each end"""
    s = "".join(c for c in unicodedata.normalize("NFD", str(s or "").lower()) if not unicodedata.combining(c))
    return " " + re.sub(r"[^a-z0-9]+", " ", s).strip() + " "


def place_tags(source, names):
    """the places a source line names, as whole words"""
    low = _words(source)
    return [nm for nm in names.values() if _words(nm) in low]


def verdict(r):
    o, st, res = r.get("outcome"), r.get("status"), (r.get("result") or "").strip()
    if o in ("correction", "superseded") or st in ("correction", "superseded"):
        return None
    if o == "found":
        return "yield"
    if o == "part" or (o == "done" and st == "part"):
        return "partial"
    if o == "blocked" or st == "wall":
        return "blocked"
    if o in ("outstanding", "not-yet"):
        return "pending"
    if o == "done" and st == "done":
        if _NIL.match(res):
            return "nothing"
        if _FOUND.match(res):
            return "yield"
    return None


def load(root):
    people = []
    for p in _jl(root, "site/src/data/people.json"):
        places = [p.get(k) for k in ("birthPlace", "deathPlace", "burialPlace")] + [e.get("place") for e in (p.get("events") or [])]
        people.append({"surname": p.get("surname") or "", "places": [x for x in places if x]})
    names = place_names(people)
    rows = []
    for r in _jl(root, "site/src/data/searched.json"):
        v = verdict(r)
        if v is None:
            continue
        tags = [str(t) for t in (r.get("tags") or [])]
        for pl in place_tags(r.get("source"), names):
            if pl not in tags:
                tags.append(pl)
        rows.append({"src": r.get("source") or "", "what": r.get("scope") or "", "when": r.get("when") or "", "outcome": v,
                     "tags": tags, "url": r.get("url") or "", "waypoint": r.get("waypoint") or "", "key": r.get("key") or ""})
    fams = [{"slug": _fold(f["surname"]), "label": f["surname"]} for f in _jl(root, "site/src/data/families.json") if f.get("surname")]
    living = []
    lp = os.path.join(root, "private", "living.json")
    if os.path.exists(lp):
        living = [n for n in (_jl(root, "private/living.json").get("names") or []) if isinstance(n, str)]
    else:
        print("  NOTE  private/living.json is not here: no register row can be checked against the living names")
    return {"rows": rows, "holdings": [], "people": people, "families": fams, "living_names": living,
            "atlas_places": _jl(root, "data/tree-page/atlas-data.json")["places"], "place_map": _jl(root, "data/tree-page/place_map.json")}
