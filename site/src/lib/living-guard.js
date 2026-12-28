/* The people What's new must not show, in the shape buildPulse({ living }) takes (kit/docs/whats-new.md, items 3, 4 and 8).

   SOURCE: the archive's own people file, src/data/people.json, whose `living` flag is written by tools/build.py from tools/living_v2.py (the kit's living_rule.py):
   the same flag the person pages, the printed-year gate and check:living-v2 use. Nothing is typed here and no name is held in this file. `presumedLiving` is NOT
   read: in this archive it is not the living test (living_v2.py replaced it), and the people it once covered are ordinary pages. A possible minor is "held out"
   (data/held-out.json): such a person is not in people.json at all, has no page and is nobody's relative, so no `for` link can reach one.

   The guard drops, from the people strip, the "found for" chips, the was / now chips and the feed: a `for` person whose page is a living person's page, any chip or
   feed text that says a living person's name, and a chip that carries a year on or after the living line (the kit's cutoffYear(): 80 years back, 1946 in 2026).
   Kept as its own module, with no JSON import, so tools/check_whatsnew_living.mjs can run it in plain node. */
import { cutoffYear } from "@daviddef/archive-kit/lib/person.js";

/* the archive's own way of comparing names (src/lib/people.js norm): a bracketed note, quotes and case do not make a different name */
const norm = (s) => String(s || "").replace(/\s*\(.*?\)\s*/g, " ").replace(/[’‘]/g, "'").replace(/[«»"]/g, "").replace(/\s+/g, " ").trim().toLowerCase();

/* NAMES. A shared name is not an identification (people.js): the archive holds several people called alike, and a living person's name is often a dead
   namesake's. So a name guards only when it is (a) two or more words (a lone first name would match any "Roy Mazza") and (b) borne by no one who is not
   living; otherwise the withheld PAGE (`paths`) is what keeps the living person out, and a dead namesake's "found for" chip, whose page is another address,
   stays. (The first draft of this guard passed every name and would have dropped 21 dead namesakes' chips from the log.) */
export function livingGuardFor(people, todayYear = null) {
  const all = Array.isArray(people) ? people : [];
  const live = all.filter((p) => p && p.living === true && p.slug);
  const dead = new Set(all.filter((p) => p && p.living !== true).map((p) => norm(p.name)));
  const names = live.map((p) => p.name).filter((n) => typeof n === "string" && norm(n).includes(" ") && norm(n) !== "[unnamed]" && !dead.has(norm(n)));
  return {
    paths: live.map((p) => `/people/${p.slug}/`),
    slugs: live.map((p) => p.slug),
    names,
    cutoffYear: cutoffYear(todayYear),
  };
}
