# The Mazza Archive

An evidence-first family archive for the **Mazza** family of **Piedimonte Etneo** (province of
Catania, Sicily) — and of **Briatico** and **Scilla** in Calabria, of New York and Buenos Aires,
and of Brisbane.

> The Mazza name reached back **four generations** when this archive opened, stopping at a man with
> no dates at all. One day in the Sicilian registers took it to **seven generations** and
> **Mariano Mazza and Maria Catalano**, and joined **a hundred and ten cousins** to the line —
> every Sicilian step a document.
>
> The same day cost the archive its other headline. The Calabrian **Prostamo of Briatico** were said
> to run nine generations to **1697**. Audited that day, they could not carry it. Marriage papers read
> since take the line, act by act, to **Pasquale Prostamo of Pizzo**, born about 1753; the two
> generations above him still rest on the family tree alone. **A surname is a poor guide to where a
> family comes from — and an undated pedigree is a poor guide to anything.**

Built from a MyHeritage tree contributed by **Michael Mazza**, exported 9 September 2026.
Sister archive to [The Falco Archive](https://github.com/daviddef/TheFalco).

## What is here

Counts as built on 30 November 2026. The site's own pages are the current figures.

- **1,128 people**, 506 households, 54 places, 232 surnames. 132 are held as living, and 25 more who may
  be children are not published.
- **The ancestors of the two children.** 121 people across ten generations, counted against the 2,046
  there ought to be: complete for parents and grandparents, 24 of 128 at the seventh generation, and 2 at
  the tenth.
- **The Mazza name line runs seven generations**, from **Mariano Mazza**, born about 1809, to two children
  born in Brisbane. It was four generations deep, ending at an undated Rosario, on the morning the archive
  was built.
- **The four quarters.** Four grandparents born 1920–1928 in three towns that had no connection to each
  other, all four in Queensland by 1954.
- **Four plots in a row.** Those same four lie in **consecutive plots V-1026 to V-1029** at Nudgee, buried
  in the order they died, nineteen years between the first and the last.
- **Ships, named.** The tree recorded crossings and no vessel; the National Archives of Australia
  passenger index and the arrival lists have since named many of them (`/crossings/`).
- **Two emigrations, fifty years apart** — to New York, and then to Fremantle and Brisbane from 1949 — and
  a third branch to **Buenos Aires**.
- **Photographs** of people who are not living, saved before the MyHeritage links expired on 16 September 2026.

## The hundred and ten, joined

The export arrived as **fourteen disconnected components**: one of 479 people, one of **110
Piedimonte Etneo Mazza attached to this family by nothing at all**, and twelve fragments. Closing
that gap was the archive's largest open question, and it was closed on the day it opened.

**Piedimonte Etneo, Nati 1873, atto 3** names Salvatore Mazza's father as **«Rosario Mazza di
Mariano», aged 28**, and his mother as **Leonarda Bonanno di Gaetano**. Marriage proclamations of
**1898, 1902 and 1910** give Rosario's age again (53, 55, 65) and name three more sons —
**Salvatore, Giovanni, Ignazio** — with birth acts adding **Orazio** (1877), **Gaetano** (1880) and
**Santo** (c. 1882). The tree's unattached Rosario has a wife called **Leonarda** and sons
**Orazio, Ignazio and Giovanni**. One man.

All hundred and ten are the families of **Michael Rocco Mazza's great-great-uncles**. The main
component held **577 people** on 30 November 2026.

The join is **declared**, not inferred: automatic merges here require evidence inside the export,
and this argument comes from outside it. It lives in `data/documented-joins.tsv` with its citation,
and is published in full at
[/the-hundred-and-ten](https://mazza.defranceski.com/the-hundred-and-ten/) so it can be
attacked.

The build still merges two records only on **evidence** — the same birth year, or the same parents,
or the same spouse and children. A shared name is not evidence: this tree holds four undated men
called Rosario Mazza and four called Giuseppe Arena. **Shared names are still left
standing apart** (50 on 30 November 2026) rather than invent a descent.

## Method

| | |
|---|---|
| **Documented** | A named source with a reference, and where possible the scan. |
| **Inferred** | A reasoned conclusion from documented facts, with the reasoning written out so it can be overturned. |
| **Superseded** | Asserted in the family record, and now displaced by a document that says otherwise. |
| **Disputed** | Asserted in the family record but unsupported, or contradicted, by what can be seen. |
| **Family lore** | Told, remembered, not corroborated. Kept because it is precious; labelled because pretending otherwise is how family myths become family history. |

Most of this archive currently sits at a fourth level the Falco archive did not need: **asserted by
the family tree**. Converting those assertions into documents is the work.

**Living people.** A living person (80 or younger, with no death recorded) is named with their
relationships and their town and country, and nothing more. Who is living is decided in one place,
`tools/living_v2.py`, by the kit's `living_rule.py`: 80 or younger by year, no death or burial
recorded anywhere this archive has read. A public-record citation (FamilySearch, the NAA passenger
index and the like) does not make a person with a birth year "not living": it can show someone was
born or arrived, never that they died (a man born in 1948 was published as dead for that reason until
25 October 2026). Someone with no birth year is not living by this test,
so the 280 people the older "the tree cannot show they died" flag caught who are plainly dead are
ordinary pages. A living person has a page of their own with no dates, records, sources or photograph;
it is `noindex`, carries no structured data, and is out of the sitemap and the search index. A person
who may be a child is **not published at all** (David, 25 October 2026): no page, no name as anyone's
relative, no photograph. That is anyone with no death recorded who was born 18 years ago or less by year, an
undated person whose parent was born in 1975 or later, and (the kit's own test) an undated person with a
living parent. The archive's two focus children are among them, so the pedigree pages speak of "the two
children" and begin at their parents. Their GEDCOM ids are in `data/held-out.json` (`minors` lists the ones
held by the age and parent tests, which `tools/living_v2.py` adds to the kit's rule; `check:living-v2` rule 8
recomputes them from the GEDCOM). A living person's dates, sources and photographs are never built
into any file, because every committed file here is public. `npm run build` refuses to ship if that
is untrue (`check:living`, `check:living-v2` and its planted-fault self-test). A removal request is
honoured within days, without argument and without requiring a reason.

## One page per person, and the old name pages

A person has one page, `/people/<slug>/`. When other people in the archive carry the same name (the rule the old name pages used, in
`site/src/lib/namesets.js`: accents and case folded), the page has an "Others of the same name" section (`#namesakes`, the list inside
it at `#others-of-this-name`): each a link to that person's own page, with the life span and place the name page showed. A living
person's page has no such section, because the kit draws a living person's name, relationships and town and no other section; a living
person is still listed, as a name and a town, on the pages of the others of their name.

The old name addresses `/who/<name>/` are static redirects made by `astro.config.mjs` from the same file: a name one person bears goes
to that person's page; a name several bear goes to its first bearer's page at `#others-of-this-name` (the earliest born who is not
living, else slug order; a name only living people bear goes to the first of them, with no fragment). `/who/` ("Every Name") is still
an alphabetical list of names and links each to the person page(s) of that name. What still has a page under `/who/` is a name the
archive only READ in a register act (`site/src/data/read-names.json`): no person page exists to send it to.
`npm run check:namesakes` (`tools/checknamesakes.py`, with its own planted faults) derives the sets again from the built person pages
and fails when a page's list is not exactly the other bearers of its name, when an old address lands nowhere or on the wrong section,
or when `/who/` links a name page.

## Running it

```bash
cd site
npm install
npm run dev      # http://localhost:4326
npm run build    # static output in site/dist
```

`npm run build` does not rebuild `people.json`: after a change to the export, to `data/display-*.tsv`, to
`data/documented-*.tsv` or to `data/corrections.tsv`, run the builders in `tools/` first (`build.py` and those after
it), then `python3 tools/build-tree-page.py`, which the build checks.

Deploys to GitHub Pages on every push to `main`: <https://mazza.defranceski.com/>.

## Layout

```
sources/mazza-myheritage.ged     the export everything is built from
tools/                           the builders and the gates (ged.py, build.py, ...)
data/                            the tables the archive writes by hand (*.tsv) and the files built from them
photos/                          photographs of people who are NOT living; a living person's photograph is never kept here
site/src/data/                   people, quarters, spine, places, families, crossings, burials
site/src/pages/                  the archive itself
```

## The work

The Italian civil registers on the Antenati portal of the state archives are the main source: most rows of the
search log (`/searched/`) are Antenati volumes for the Catania and Reggio Calabria towns and for Briatico and Pizzo.
What is still wanted is on `/worklist/` and `/open-questions/`; among it are the access requests to the National
Archives of Australia.
