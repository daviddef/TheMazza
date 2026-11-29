#!/usr/bin/env python3
"""Two things the archive is FOR.

1. The ancestors of the two children of Michael Rocco Mazza and Stefanie D'Arcy
   — every one the tree can reach, by generation, with the gaps counted rather
   than glossed. A pedigree that does not say how much of itself is missing is
   a advertisement. The two children are NOT NAMED and have no record here
   (possible minors, held out: tools/living_v2.py possible_minors, 25 October
   2026); generation 1 is their parents, so every count is what it was.

2. The Mazza and the Arena as SURNAMES — every bearer in the tree, sorted into
   the descent groups they actually belong to, and honest about which of those
   groups are joined to the family and which merely share a name.
"""
import json, collections

P = {r["id"]: r for r in json.load(open("site/src/data/people.json"))}
BY_SLUG = {r["slug"]: r for r in P.values()}
ANCHORS = []                              # the two children are held out: no record, so no anchor
PARENTS = ["@I26@", "@I362@"]             # their parents: generation 1 of every count below

def brief(pid):
    r = P[pid]
    return {"id": pid, "slug": r["slug"], "name": r["name"], "surname": r["surname"],
            "born": r.get("born"), "died": r.get("died"),
            # A register-proved person's dates are usually BOUNDS — «before 7
            # October 1872» — and 66 of them are. The integers above are None
            # for those, so the text has to travel with them or the pedigree
            # prints an em dash for a man whose death this archive can place
            # within a day.
            "bornText": r.get("bornText", ""), "diedText": r.get("diedText", ""),
            "fromRegister": bool(r.get("fromRegister")),
            "registerSources": r.get("registerSources", [])[:2],
            "living": bool(r.get("living")),
            "birthPlace": r.get("birthPlace", ""), "comp": r.get("comp", 0)}

# ---------------------------------------------------------------- ancestors
def ancestry(starts):
    """{generation: [ids]} above the two held-out children. Gen 1 = their parents (`starts`)."""
    gens, frontier, seen = collections.defaultdict(list), [], set(starts)
    for s in starts:
        gens[1].append(s)
        frontier.append((s, 1))
    while frontier:
        pid, g = frontier.pop(0)
        for par in P.get(pid, {}).get("parents", []):
            if par["id"] in seen:
                continue
            seen.add(par["id"])
            gens[g + 1].append(par["id"])
            frontier.append((par["id"], g + 1))
    return gens

gens = ancestry(PARENTS)
rows = []
for g in sorted(gens):
    people = [brief(i) for i in gens[g]]
    people.sort(key=lambda r: (r["surname"], r["name"]))
    towns = collections.Counter(r["birthPlace"] for r in people if r["birthPlace"])
    rows.append({
        "gen": g, "possible": 2 ** g, "found": len(people),
        "people": people,
        "towns": [{"name": t, "n": n} for t, n in towns.most_common()],
    })

total_found = sum(r["found"] for r in rows)
json.dump({"anchors": [brief(a) for a in ANCHORS],
           "generations": rows,
           "total": total_found,
           "deepest": max(rows, key=lambda r: r["gen"])["gen"]},
          open("site/src/data/ancestors.json", "w"), indent=1, ensure_ascii=False)

print(f"ancestors of the two children: {total_found} across {len(rows)} generations")
for r in rows:
    pct = 100 * r["found"] / r["possible"]
    print(f"  gen {r['gen']:2d}: {r['found']:3d} of {r['possible']:4d} possible ({pct:5.1f}%)  "
          f"{', '.join(t['name'].split(',')[0] for t in r['towns'][:3])}")

# ------------------------------------------------------- surnames as families
spine_ids = {i for gl in gens.values() for i in gl} | set(ANCHORS)

def descent_groups(surname):
    """Sort every bearer of a surname into the descent group they sit in.

    A group is the set of people reachable from one another through parent and
    child links *among bearers of this name and their spouses* — in practice,
    one family. Groups are reported separately and never merged: two Mazza
    groups in one town are two groups until a record joins them.
    """
    members = [r for r in P.values() if (r["surname"] or "").lower() == surname.lower()]
    ids = {r["id"] for r in members}
    adj = collections.defaultdict(set)
    for r in members:
        for kind in ("parents", "children", "spouses"):
            for o in r.get(kind, []):
                if o["id"] in ids:
                    adj[r["id"]].add(o["id"])
                    adj[o["id"]].add(r["id"])
    seen, groups = set(), []
    for r in members:
        if r["id"] in seen:
            continue
        stack, comp = [r["id"]], []
        seen.add(r["id"])
        while stack:
            c = stack.pop()
            comp.append(c)
            for n in adj[c]:
                if n not in seen:
                    seen.add(n)
                    stack.append(n)
        groups.append(comp)
    out = []
    for comp in groups:
        # ORDER THE PEOPLE FIRST, AND ON A KEY THAT CANNOT TIE.
        # The walk above pushes from `adj[c]`, which is a set, so it hands the
        # group back in an order that changes with the interpreter's hash seed.
        # Sorting on (year, name) does not launder that: this surname runs to
        # four undated Giovanni Mazza and five undated Anna Arena, so the key is
        # a dead tie for them and a stable sort just preserves whatever the
        # walk did. Two builds of identical data swapped the namesakes, and
        # every figure drawn off this list below — the towns, the component,
        # the earliest year — inherited the coin toss, because Counter reports
        # ties in insertion order. The slug is the tie-break because it is
        # unique by construction and frozen in person-slugs.json for good.
        ppl = sorted((brief(i) for i in comp),
                     key=lambda r: (r["born"] or 9999, r["name"], r["slug"]))
        years = [p["born"] for p in ppl if p["born"]]
        towns = collections.Counter(p["birthPlace"] for p in ppl if p["birthPlace"])
        comp_counts = collections.Counter(p["comp"] for p in ppl)
        out.append({
            "n": len(ppl),
            "earliest": min(years) if years else None,
            "latest": max(years) if years else None,
            # Commonest first, then alphabetically — so an even split between
            # two towns stops depending on which one was counted first.
            "towns": [t for t, _ in sorted(towns.items(), key=lambda kv: (-kv[1], kv[0]))[:3]],
            "component": min(comp_counts.items(), key=lambda kv: (-kv[1], kv[0]))[0],
            "onSpine": sorted({p["name"] for p in ppl if p["id"] in spine_ids}),
            # WHICH ROWS ARE ANCESTORS, BY SLUG. A page marks a row from this
            # list and never by name: a family reuses its names, and matching on
            # them marked every namesake of an ancestor as one, a child who died
            # at three weeks among them. It sits on the group, because
            # «onSpine» may not be set on a living person's own row.
            "ancestorSlugs": sorted(p["slug"] for p in ppl if p["id"] in spine_ids),
            "people": ppl,
        })
    # Spine groups first, then the biggest; the earliest slug settles the rest,
    # because most of these groups are a single undated bearer and so tie on
    # both of the keys that matter.
    out.sort(key=lambda g: (-len(g["onSpine"]), -g["n"], g["people"][0]["slug"]))
    return out

focus = {}
for sn in ("Mazza", "Arena"):
    groups = descent_groups(sn)
    focus[sn] = {
        "surname": sn,
        "total": sum(g["n"] for g in groups),
        "groups": groups,
    }
    print(f"\n{sn}: {focus[sn]['total']} bearers in {len(groups)} descent groups")
    for i, g in enumerate(groups, 1):
        mark = f"  ← ON THE SPINE ({', '.join(g['onSpine'])})" if g["onSpine"] else ""
        print(f"   group {i:2d}: {g['n']:3d} people, comp {g['component']}, "
              f"{g['earliest'] or '····'}–{g['latest'] or '····'}, "
              f"{g['towns'][0] if g['towns'] else 'no place'}{mark}")

json.dump(focus, open("site/src/data/focus.json", "w"), indent=1, ensure_ascii=False)
