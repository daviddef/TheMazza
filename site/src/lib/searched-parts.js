/* The search log, cut into pages by the place searched.

   One page held every row and weighed more than five megabytes. The rows are shared out here and nowhere else: a row
   goes to the FIRST part whose words appear in what was read (its source); failing that, in what was looked for; and
   failing that to the last part. Order matters: a row naming two places lands with the first one listed. Every row is
   on exactly one page. */
import searched from "../data/searched.json";

export const PARTS = [
  { slug: "piedimonte", name: "Piedimonte Etneo", words: /piedimonte/i },
  { slug: "linguaglossa", name: "Linguaglossa and its neighbours", words: /linguaglossa|castiglione|fiumefreddo/i },
  { slug: "riposto-mascali", name: "Riposto and Mascali", words: /riposto|mascali/i },
  { slug: "giarre", name: "Giarre, Macchia and San Giovanni", words: /giarre|macchia|san giovanni|s\. ?giovanni|s\.? ?alfio|\bmilo\b/i },
  { slug: "scilla", name: "Scilla", words: /scilla|favazzina|solano/i },
  { slug: "briatico", name: "Briatico, Pizzo and the Vibo side", words: /briatico|zambrone|pizzo|potenzoni|vibo|tropea|san costantino/i },
  { slug: "elsewhere", name: "Australia, America and elsewhere", words: null },
];

const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
/* searched.json carries `when` as ISO for the Record Atlas tracker; the page shows the day as it was always written */
export const day = (iso) => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(iso || ""); return m ? `${+m[3]} ${MON[+m[2] - 1]} ${m[1]}` : (iso || ""); };

export const partOf = (r) => {
  const named = PARTS.filter((p) => p.words);
  return (named.find((p) => p.words.test(r.source || ""))
    || named.find((p) => p.words.test(r.scope || ""))
    || PARTS[PARTS.length - 1]).slug;
};

export const byPart = PARTS.map((p) => {
  const rows = searched.filter((r) => partOf(r) === p.slug);
  return { ...p, rows, done: rows.filter((r) => r.status === "done").length };
});
