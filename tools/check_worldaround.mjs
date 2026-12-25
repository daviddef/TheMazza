// The stops «What was happening around them» draws from (site/src/lib/worldaround.js), tested on invented people. Run from site/:
//   node ../tools/check_worldaround.mjs
import { worldStops, worldFor } from "../site/src/lib/worldaround.js";
const slice = { places: [{ n: "Pizzo", ev: ["flu", "holo"] }, { n: "Brisbane", ev: ["flu", "covid"] }, { n: "Nudgee", ev: ["covid"] }, { n: "Atlantis" }] };
const events = { flu: { name: "Flu", from: 1918, to: 1920 }, holo: { name: "Holocaust", from: 1941, to: 1945 }, covid: { name: "COVID", from: 2020, to: 2023 } };
let n = 0, bad = 0;
const eq = (label, got, want) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)) { bad++; console.log(`  FAIL  ${label}\n        got  ${JSON.stringify(got)}\n        want ${JSON.stringify(want)}`); } };
const ids = (l) => l.map((e) => e.id + (e.maybe ? "?" : ""));
const base = { born: 1890, died: 1960, birthPlace: "Pizzo, Calabria, Italy", events: [{ what: "born", year: 1890, place: "Pizzo, Calabria, Italy" }] };

eq("born at Pizzo, died in 1960 with no other place: the flu and the Holocaust", ids(worldFor(base, slice, events)), ["flu", "holo"]);
eq("a dated arrival in Brisbane in 1925: the flu is Pizzo's, the later events are not Pizzo's", ids(worldFor({ ...base, events: [...base.events, { what: "arrival", year: 1925, place: "Brisbane, Queensland" }] }, slice, events)), ["flu"]);
eq("an undated move to Brisbane (place of death only): Pizzo's later events are only possible (maybe)", ids(worldFor({ ...base, deathPlace: "Brisbane, Queensland" }, slice, events)), ["flu?", "holo?"]);
eq("a death with a place and a year draws no second stop's earlier events, and says the move was undated", worldStops({ ...base, events: [...base.events, { what: "died", year: 1960, place: "Brisbane, Queensland" }] }).stops, [{ name: "Pizzo", from: null }, { name: "Brisbane", from: null }]);
eq("a burial or baptism place is not a stop", worldStops({ ...base, events: [...base.events, { what: "baptised", year: 1890, place: "Nudgee" }, { what: "buried", year: 1960, place: "Nudgee" }] }).stops, [{ name: "Pizzo", from: null }]);
eq("a living person gets nothing", worldFor({ ...base, living: true }, slice, events), []);
eq("no numeric birth year: nothing", [worldStops({ ...base, born: undefined }), worldStops({ ...base, born: "about 1890" })], [null, null]);
eq("no birth place: nothing", worldStops({ born: 1890, events: [] }), null);
eq("no death year: the window ends at the latest dated year, not today", worldStops({ ...base, died: undefined, events: [...base.events, { what: "lived", year: 1930, place: "Pizzo" }] }).end, 1930);
eq("the same place twice in a row is one stop", worldStops({ ...base, events: [...base.events, { what: "lived", year: 1920, place: "Pizzo, Calabria" }] }).stops, [{ name: "Pizzo", from: null }]);
eq("a place the Atlas slice does not hold draws nothing", ids(worldFor({ ...base, birthPlace: "Atlantis" }, slice, events)), []);
if (bad) { console.log(`  FAIL  ${bad} of ${n} checks`); process.exit(1); }
console.log(`  ok    ${n} checks: «what was happening around them» is drawn from dated places only`);
