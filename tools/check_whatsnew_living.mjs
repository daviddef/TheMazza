// What's new never shows a living person (Kit v3 `buildPulse({ living })`, wired in site/src/lib/pulse.js from site/src/lib/living-guard.js).
// Run from site/:   node ../tools/check_whatsnew_living.mjs [--dist dist]
//
// 1. WIRING, on a MADE-UP fixture (no real person is named anywhere in this file): the guard built from a people list holds exactly the people flagged
//    `living` (never a `presumedLiving` flag, never a held-out id), and run through the Kit's buildPulse it keeps the living person out of the people
//    strip, the "found for" chips, the was / now chips and the feed, while the dead person stays. The same data WITHOUT the guard shows the living person,
//    so the test can tell a working guard from no guard (a planted fault: it must fail).
// 2. THE BUILT SITE (with --dist, as `npm run build` does after the pages exist): for every person this archive's own people.json flags living, no
//    /whats-new/ page, older-days file or the feed carries their page address, and none carries their name where the name is theirs alone (two or more words, no dead namesake: a shared name is not an identification).
//    Only counts are printed; no name is.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const site = path.join(here, "..", "site");
const kit = pathToFileURL(path.join(site, "node_modules", "@daviddef", "archive-kit", "kit", "lib")).href;
const { buildPulse } = await import(kit + "/pulse.js");
const { peopleOf, feedEntries, atomFeed } = await import(kit + "/wn.js");
const { livingGuardFor } = await import(pathToFileURL(path.join(site, "src", "lib", "living-guard.js")).href);

let n = 0, bad = 0;
const ok = (label, cond, detail) => { n++; if (!cond) { bad++; console.log(`  FAIL  ${label}${detail ? "\n        " + detail : ""}`); } };

/* ---- 1. the wiring, on invented people ---- */
const LIVING = { slug: "zz-testliving", name: "Zzaq Testliving", living: true };
const DEAD = { slug: "zz-testdead", name: "Qqor Testdead", living: false };
const PRESUMED = { slug: "zz-testpresumed", name: "Xxel Testpresumed", living: false, presumedLiving: true };
const SHARED_L = { slug: "zz-shared", name: "Wwik Sharedname", living: true }, SHARED_D = { slug: "zz-shared-2", name: "Wwik Sharedname", living: false };
const LONE = { slug: "zz-lone", name: "Vvon", living: true };
const people = [LIVING, DEAD, PRESUMED, SHARED_L, SHARED_D, LONE, { slug: "unnamed-1", name: "[unnamed]", living: true }];
const g = livingGuardFor(people, 2026);
ok("the guard holds the person flagged living", g.paths.includes("/people/zz-testliving/") && g.slugs.includes("zz-testliving") && g.names.includes("Zzaq Testliving"));
ok("the guard holds no dead person, no presumedLiving person, no unnamed placeholder", !g.paths.includes("/people/zz-testdead/") && !g.paths.includes("/people/zz-testpresumed/") && !g.paths.includes("/people/zz-shared-2/") && !g.names.includes("[unnamed]") && g.paths.length === 4);
ok("a name shared with a dead person, or a lone first name, is not held as a NAME (the living page is held by its address)", !g.names.includes("Wwik Sharedname") && !g.names.includes("Vvon") && g.paths.includes("/people/zz-shared/") && g.paths.includes("/people/zz-lone/"));
ok("the living line is the Kit's derived one (80 years back: 1946 in 2026)", g.cutoffYear === 1946);

const row = (day, extra) => ({ when: `2026-12-${day}`, status: "found", src: "FamilySearch — Fixture register", what: "baptisms read", ...extra });
const searched = [
  row("10", { for: [["/people/zz-testliving/", "Zzaq Testliving"], ["/people/zz-testdead/", "Qqor Testdead"]] }),
  row("11", { for: [["/people/zz-testliving/", "Zzaq Testliving"]] }),
  row("12", { what: "burial of Zzaq Testliving read", for: [["/people/zz-testdead/", "Qqor Testdead"]] }),
  row("13", { src: "Fixture — register for Zzaq Testliving", for: [["/people/zz-testpresumed/", "Xxel Testpresumed"]] }),
  row("09", { for: [["/people/zz-shared/", "Wwik Sharedname"], ["/people/zz-shared-2/", "Wwik Sharedname"], ["/people/zz-lone/", "Vvon"]] }),
];
const corrections = [
  { when: "2026-12-12", what: "A claim corrected", wasChip: "the tree says Zzaq Testliving", nowChip: "the register says Qqor" },
  { when: "2026-12-11", what: "A year on the living line", wasChip: "the tree says 1962", nowChip: "the register says 1888" },
  { when: "2026-12-10", what: "A safe one", wasChip: "the tree says 1887", nowChip: "the register says 1888" },
];
const build = (living) => buildPulse({ searched, corrections, today: "2026-12-14", living });
const text = (p) => {
  const items = feedEntries(p, { guard: p.guard, at: (e) => "https://example.test/#" + e.iso });
  const xml = atomFeed(items, { site: "https://example.test/", title: "t", subtitle: "s", self: "https://example.test/f.atom", page: "https://example.test/whats-new/" });
  return { items, xml, strip: peopleOf(p.entries, p.guard), all: JSON.stringify(p.entries) + xml };
};

const withG = text(build(g));
const noG = text(build(null));
const LIV = /zz-testliving|zzaq|testliving/i;
ok("PLANTED FAULT: with no guard the living person IS in the strip (so the checks below can fail)", noG.strip.some(([h]) => h === "/people/zz-testliving/") && LIV.test(noG.xml));
ok("the people strip has no living person", !withG.strip.some(([h, nm]) => LIV.test(h + nm)));
ok("no row's \"found for\" chips name a living person", !JSON.stringify(build(g).entries.map((e) => e.people)).match(LIV));
ok("the feed names no living person and links none", !LIV.test(withG.xml), "a living person is in the feed");
ok("a row whose text names a living person is not printed in the feed", !/burial of Zzaq/i.test(withG.xml));
ok("the dead person is still in the strip", withG.strip.some(([h]) => h === "/people/zz-testdead/"));
ok("a person who is only presumedLiving is NOT withheld (this archive's rule is `living`; presumedLiving is not the test)", withG.strip.some(([h]) => h === "/people/zz-testpresumed/"));
ok("a dead namesake of a living person stays in the strip; the living one (same name, other page) and a lone-named living person do not", withG.strip.some(([h]) => h === "/people/zz-shared-2/") && !withG.strip.some(([h]) => h === "/people/zz-shared/" || h === "/people/zz-lone/"), JSON.stringify(withG.strip));
const chips = build(g).entries.filter((e) => e.kind === "corrected").map((e) => `${e.wasChip}|${e.nowChip}`);
ok("a was / now chip that names a living person, or carries a year on the living line, shows neither half; a safe one shows both", chips.length === 3 && chips.filter((c) => c === "|").length === 2 && chips.includes("the tree says 1887|the register says 1888"), JSON.stringify(chips));

/* ---- 2. the built site ---- */
const i = process.argv.indexOf("--dist");
if (i > 0) {
  const dist = path.resolve(process.argv[i + 1] || "dist");
  const all = JSON.parse(fs.readFileSync(path.join(site, "src", "data", "people.json"), "utf8"));
  const live = all.filter((p) => p.living === true);
  const g = livingGuardFor(all);   // a living person's NAME counts only where it is theirs alone (two or more words, no dead namesake): a shared name is not an identification
  const files = [];
  const page = path.join(dist, "whats-new", "index.html");
  const feed = path.join(dist, "whats-new.atom");
  ok("the built site has /whats-new/ and the feed", fs.existsSync(page) && fs.existsSync(feed), `${page} ${feed}`);
  if (fs.existsSync(page) && fs.existsSync(feed)) {
    files.push(page, feed);
    const od = path.join(dist, "whats-new-older");
    if (fs.existsSync(od)) for (const f of fs.readdirSync(od)) if (f.endsWith(".json")) files.push(path.join(od, f));
    const body = files.map((f) => fs.readFileSync(f, "utf8")).join("\n").toLowerCase();
    let hits = 0;
    for (const p of live) {
      const slug = String(p.slug).toLowerCase();
      if (body.includes(`/people/${slug}/`) || body.includes(`/people/${slug}"`)) hits++;
      else if (g.names.includes(p.name) && body.includes(String(p.name).trim().toLowerCase())) hits++;
    }
    ok(`none of this archive's ${live.length} living people is in /whats-new/, its ${files.length - 2} older-days files or the feed`, hits === 0, `${hits} living people found in the built What's new`);
    if (hits === 0) console.log(`  ok    checked ${files.length} built files against ${live.length} living people (counts only)`);
  }
}
if (bad) { console.log(`  FAIL  ${bad} of ${n} checks`); process.exit(1); }
console.log(`  ok    ${n} checks: What's new keeps living people out of the strip, the chips and the feed`);
