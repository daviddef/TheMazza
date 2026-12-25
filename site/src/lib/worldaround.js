/* «WHAT WAS HAPPENING AROUND THEM»: the mass-death events the Record Atlas dates and places at somewhere this person was, in years they could
   have been there (kit PersonWorldAround; kit lib/personstory.js eventsAroundStops says how a window is drawn). Written 25 December 2026.

   THE STOPS COME ONLY FROM WHAT people.json DATES. Nothing is guessed, and no year is estimated:
     - the first stop is the birth place, reached at the birth year. No numeric birth year, or no birth place: no section.
     - an `arrival` event with a place and a year is a stop reached in that year.
     - a `lived`, `marriage` or `died` event with a place and a year, and a place of death with no dated event, is a place the person WAS, not
       a year they reached it: it is a stop with `from: null`, so the kit draws nothing for it unless it is the last place, and marks the
       events in the place before it «maybe» from the arrival there on. Baptism, burial and departure are not places a person lived.
     - a place already the previous stop is not a new stop.
   The window ends at the death year; with none, at the latest year the person is dated at, never at today (a person with no death year is
   not claimed to have lived through the next pandemic). A LIVING person gets nothing: the page does not call this for them, and the section is
   not drawn for them by the kit either. */
import { eventsAroundStops } from "@daviddef/archive-kit/lib/personstory.js";

const first = (s) => String(s || "").split(",")[0].trim();
const yr = (e) => (Number.isInteger(e && e.year) ? e.year : null);

export function worldStops(p) {
  if (!p || p.living || !Number.isInteger(p.born)) return null;
  const events = p.events || [];
  const bornEv = events.find((e) => e.what === "born") || {};
  const birth = first(p.birthPlace || bornEv.place);
  if (!birth) return null;
  const stops = [{ name: birth, from: null }];
  const dated = events.filter((e) => ["arrival", "lived", "marriage", "died"].includes(e.what) && first(e.place) && yr(e) !== null)
    .sort((a, b) => a.year - b.year);
  const push = (name, from) => { if (name && name !== stops[stops.length - 1].name) stops.push({ name, from }); };
  for (const e of dated) push(first(e.place), e.what === "arrival" ? e.year : null);
  if (!dated.some((e) => e.what === "died")) push(first(p.deathPlace), null);
  const years = [p.born, ...events.map(yr).filter((y) => y !== null)];
  const end = Number.isInteger(p.died) ? p.died : Math.max(...years);
  return { stops, born: p.born, end };
}

export function worldFor(p, slice, events) {
  const w = worldStops(p);
  if (!w) return [];
  return eventsAroundStops(w.stops, w.born, w.end, slice, events);
}
