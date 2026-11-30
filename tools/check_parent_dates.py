#!/usr/bin/env python3
"""Parent and child dates that cannot both be right. A WARNING, never a failure.

check:kin reads each person's own two dates. Nothing compared a parent's dates with a child's, so a child born
before its father, or years after its mother's death, drew on the chart without a word. This reads every parent
edge in people.json and prints the ones the years do not allow:

  parent too young    born less than 13 years before the child (or after it)
  parent too old      a mother more than 52, a father more than 75, years before the child
  child after death   born after the year of the mother's death, or more than one year after the father's

Years only, so each limit is loose on purpose. A pair with a living person in it is counted and not named: the
build log of a public repository is not the place for it. It exits 0 whatever it finds; the list is the product.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
YOUNG, OLD_MOTHER, OLD_FATHER = 13, 52, 75


def year(v):
    m = re.search(r"\b(1[5-9][0-9]{2}|20[0-2][0-9])\b", str(v if v is not None else ""))
    return int(m.group(1)) if m else None


def judge(child, parent):
    """Reasons this parent edge cannot be right, as text; [] when the years allow it or do not say."""
    cb, pb, pd = year(child.get("born")), year(parent.get("born")), year(parent.get("died"))
    if cb is None:
        return []
    sex = parent.get("sex")
    out = []
    if pb is not None:
        gap = cb - pb
        if gap < YOUNG:
            out.append(f"parent born {pb}, child born {cb}: {gap} years")
        elif gap > (OLD_MOTHER if sex == "F" else OLD_FATHER):
            out.append(f"parent born {pb}, child born {cb}: {gap} years")
    if pd is not None and cb > pd + (0 if sex == "F" else 1):
        out.append(f"parent died {pd}, child born {cb}")
    return out


def main():
    doc = json.load(open(ROOT / "site/src/data/people.json", encoding="utf-8"))
    rows = doc if isinstance(doc, list) else doc["people"]
    by = {r["slug"]: r for r in rows}
    edges, named, hidden = 0, [], 0
    for child in rows:
        for ref in child.get("parents") or []:
            parent = by.get(ref.get("slug"))
            if not parent:
                continue
            edges += 1
            why = judge(child, parent)
            if not why:
                continue
            if child.get("living") or parent.get("living"):
                hidden += 1
                continue
            named.append(f"{parent['slug']} -> {child['slug']} ({ref.get('via') or 'tree'}): {'; '.join(why)}")
    if not edges:
        print("  WARN  parentdates  no parent edge was found, so nothing was examined")
        return 0
    for line in sorted(named):
        print(f"  WARN  parentdates  {line}")
    print(f"  {'WARN ' if named or hidden else 'ok   '} parentdates  {edges} parent edges read, "
          f"{len(named) + hidden} with years that cannot both be right"
          + (f" ({hidden} of them not named here)" if hidden else ""))
    return 0


def selftest():
    kid = {"born": 1850}
    assert judge(kid, {"born": 1845, "sex": "M"}), "a father of five must be reported"
    assert judge(kid, {"born": 1790, "sex": "F"}), "a mother of sixty must be reported"
    assert judge(kid, {"born": 1820, "died": 1848, "sex": "M"}), "two years after the father died"
    assert not judge(kid, {"born": 1820, "died": 1849, "sex": "M"}), "a posthumous child is possible"
    assert not judge(kid, {"born": 1825, "died": 1850, "sex": "F"}), "a death in childbirth year is possible"
    assert not judge({"born": None}, {"born": 1900}), "no child year, nothing to say"
    print("  ok    parentdates  selftest")
    return 0


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else main())
