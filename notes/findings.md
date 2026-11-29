# Findings

## 10 September 2026 — the archive established

Built from `sources/mazza-myheritage.ged`, exported from MyHeritage on 9 September 2026:
614 individuals, 212 families, 39 cited sources, 133 photographs.

### The shape of the family

Michael Rocco Mazza is the proband; the archive is anchored on his two children
(not named here: possible minors, held out of every page and list). He is David Defranceski's brother-in-law
through the D'Arcy sisters — David married Cristina D'Arcy, Michael married Stefanie D'Arcy.

**Four grandparents, three towns:**

| | Born | Town | Line depth | Reaches |
|---|---|---|---|---|
| Sebastiano Mazza | 22 Oct 1920 | Piedimonte Etneo, Catania | 4 gen | 1879 |
| Domenica Prostamo | 3 May 1928 | Briatico, Vibo Valentia | **9 gen** | **1697** |
| Rocco Arena | 12 Oct 1924 | Scilla, Reggio Calabria | 6 gen | 1821 |
| Angela Polistena | 22 Jan 1925 | Scilla, Reggio Calabria | 4 gen | 1851 |

**The family takes its name from its shallowest line.** The Mazza descent runs out after four
generations at a Rosario Mazza with no dates at all. The deepest line is the **Prostamo of Briatico**,
eight generations, and it enters through a grandmother.

### The export is not one tree

It is **14 disconnected components**. The largest holds 479 people. The second holds
**111 Piedimonte Etneo Mazza** — a complete kindred with its own marriages and cousins — **joined to
the family by nothing at all**. This is the archive's top open question.

### A merge rule that had to be rewritten

The first build merged records on **name alone**. It fused four undated Rosario Mazza into one man
and produced an **eleven-generation Mazza descent no record supports** — a pedigree manufactured by a
bug. The rule now requires corroboration beyond the name: the **same birth year**, or the **same
position in the family** (same parents, or same spouse and children).

Result: **15 genuine duplicates merged** (including the whole of Frank Mazza's household, which the
tree holds twice as `@F153@` and `@F157@`), and **58 shared names deliberately left standing apart**.

### Two emigrations, fifty years apart

- **1894–1926, to America.** Fillipo Melluso, Domenica Anile and Concetta Anile came off the same
  ship at New York on **2 August 1906**; Michele Donato into New Orleans, 11 March 1908, out of
  Palermo; Rocco Arena into New York, 12 September 1913, out of Messina.
  FindMyPast's index of the NYC book indexes names the **ship *Napoli*** for Filippo Melluso, 1906
  (NARA T612, film 1463603) — *not yet confirmed against the manifest date*.
- **1949–1957, to Australia.** Every single one out of **Genoa**. Angela and Antonino Polistena to
  Brisbane 17 June 1949; Sebastiano Mazza to Fremantle 4 October 1949; Michael Antonio Polistena
  28 May 1950; Domenica Prostamo March 1951 with an infant son; Mariano Cavallaro May 1951;
  Venera and Luciano Cavallaro 6 October 1953; Rocco Arena December 1953; Francessco Prostamo,
  aged 56, 10 October 1957. Classic chain migration, readable straight off the dates.
- **A third destination: Buenos Aires.** A Prostamo branch, 23 Argentine events 1903–1962, and not
  one crossing recorded.
- **And one before all of them.** Michele Mazza, born Catania 1909, landed Fremantle 21 April 1925
  aged about sixteen, and died in Queensland in 1926.

---

## 10 September 2026 — the Nudgee register read

Source: **Brisbane Catholic Cemeteries deceased register**, via the endpoint recorded in the Falco
archive's `australian-records-method`. Nudgee is run by the Archdiocese, not the city council, so it
is absent from the Brisbane City Council grave search.

18 surnames swept → **90 register rows** → **19 matched** to this archive with plot, register number,
date of birth, date of death and date of interment.

### The four quarters lie in four consecutive plots

| Plot | | |
|---|---|---|
| **V-1026** | Sebastiano Mazza | 22 Oct 1920 – 2 Apr 2002 |
| **V-1027** | Domenica Prostamo *(entered as Domenica Mazza)* | 3 May 1928 – 29 Jan 2010 |
| **V-1028** | Angela Polistena *(entered as Angelina Arena)* | 22 Jan 1925 – 18 Sep 2018 |
| **V-1029** | Rocco Arena | 12 Oct 1924 – 29 Oct 1999 |

Two married couples, side by side, buried in the order they died — Rocco 1999, Sebastiano 2002,
Domenica 2010, Angela 2018. **Nineteen years between the first burial and the last, and the plots
were held.** Three towns six hundred kilometres apart, four separate sailings, four adjacent graves.

### Six corrections to the tree

| Person | Field | Tree said | Register says |
|---|---|---|---|
| Domenica Prostamo | born | March 1928 | **3 May 1928** |
| Angela Polistena | born | 23 January 1925 | **22 January 1925** |
| Antonio Micale | born | 1923 | **1 March 1924** |
| Giovanna Polistena | born | 12 December 1918 | **13 December 1918** |
| Venera Cavallaro | died | 9 June 2013 | **6 September 2013** |
| Rocco Bova | died | 2000 | **28 May 2002** |

**Venera Cavallaro's is not an error but a format**: 9/6 against 6/9 — a date written day-first and
read month-first. The commonest single error in transcribed genealogy. Check any date in this archive
that looks a month or two out.

### Method notes

- **Women are in the register under their married names.** Domenica Prostamo is Domenica Mazza;
  Angela Polistena is Angelina Arena; Angelina Pagano is Angelina Armanno. A maiden-name search
  returns nothing. The matcher therefore accepts the spouse's surname as well as the person's own.
- **Prostamo, Melluso, Anile, Trungadi, Mazzitelli and Calarco return zero** at Nudgee — the Calabrian
  maiden names simply are not there, for the reason above.
- Adjacent plot numbers are a reliable signal of a married pair: V-0394/V-0395 (Cavallaro),
  V-0718/V-0719 (Armanno), V-1038/V-1039 (Bova), V-0116/V-0117 (Mazza), CHAP-207-CL/CR (Micale).

---

## Access notes, 10 September 2026

- **FamilySearch: blocked.** Site-wide `Error 15 — Access Denied` from the in-app browser, on the
  homepage as well as on search URLs, naming the proxy IP. Not a login problem. The full-text
  endpoint in `familysearch-fulltext-method` could not be reached at all this session.
- **Antenati: blocked.** 403 to curl, to WebFetch and to the in-app browser, including the home page.
  The Falco notes record Antenati rate-limiting to a blanket 403 "for roughly half an hour" after
  heavy use; this looks like the same behaviour, at a longer interval. **Retry before assuming it is
  permanent** — the endpoints in `antenati-method` are the right ones.
- **FindMyPast: works**, on a trial that ends 16 September 2026. Consistent with the Falco verdict,
  its Italian holdings are the FamilySearch index re-hosted. Its US passenger indexes are usable and
  gave the *Napoli*.
- **Brisbane Catholic Cemeteries: works**, no login, POST form. The single most productive source of
  the day.

---

## 10 September 2026 — the ships

Source: **National Archives of Australia, passenger arrivals index 1898–1972** (`PassengerSearch.aspx`),
read as a guest, no login. The index is arranged by **voyage**: one item is one ship on one date, and
every passenger aboard shares the item number.

18 surnames swept, then 18 targeted name searches. **Nine of the eighteen crossings now have a named
vessel.**

| Date | Who | Ship | From | To | NAA item |
|---|---|---|---|---|---|
| 21 Apr 1925 | Michele Mazza | ***Palermo*** | Messina | **Brisbane** | 12260784 |
| 8 May 1949 | Carmelo Armanno | ***Napoli*** | Naples | Australia | 9245202 |
| 17 Jun 1949 | Antonino Polistena | ***Surriento*** | **Naples** | Australia | 9245788 |
| 4 Oct 1949 | Sebastiano Mazza | ***Toscana*** | Genoa | Melbourne | 9243236 |
| 13 May 1951 | Mariano Cavallaro | ***Ravello*** | **Messina** | **Brisbane** | 30133235 |
| 23 Sep 1953 | Venera Cavallaro | ***Surriento*** | Italy | **Fremantle** | 30133845 |
| 23 Sep 1953 | Luciano Cavallaro | ***Surriento*** | Italy | **Fremantle** | 30133845 |
| 27 Dec 1953 | Rocco Arena | ***Sydney*** | Genoa | Fremantle | 32967991 |
| 10 Oct 1957 | Francessco Prostamo | ***Roma*** | Genoa | Fremantle | 30132189 |

### The Surriento lesson

The tree has Venera and Luciano Cavallaro arriving at **Brisbane on 6 October 1953**. The index has
them at **Fremantle on 23 September 1953**, on one item. **Both are true.** A ship out of Italy made
Fremantle first and worked round the coast; a family remembers the day they got off, not the day the
ship first touched Australia. Neither date is wrong and the archive keeps both — the same reconciliation
applies to Rocco Arena (Fremantle 27 Dec 1953, Brisbane "December 1953") and probably to Mariano
Cavallaro.

### Corrections

- **Michele Mazza** — the tree says Fremantle, from "Italy". The index says **Brisbane**, from
  **Messina**, on the *Palermo*. He arrived at the port his family would settle in twenty-four years
  later, which makes the "was he the reason?" question sharper, not weaker.
- **Antonino Polistena** — embarked at **Naples**, not Genoa.
- **Mariano Cavallaro** — **Brisbane**, from **Messina**, not Fremantle from Genoa.
- **Francessco Prostamo** — date, port and embarkation all confirmed exactly. A **Francesca Prostamo**
  is on the same voyage and is **not in the family tree**.

### Not found

**Domenica Prostamo**, March 1951, is not in the index under Prostamo *or* under Mazza. She travelled
as a married woman with a son under three; the index is transcribed from handwritten manifests and
she is probably under a misspelling. **Search the voyage, not the person** — find the Genoa sailing
reaching Fremantle in March 1951 and read the manifest for the family group.

### Method note

`PassengerSearch.aspx` POSTs to an interstitial `PleaseWait.aspx`, whose body auto-submits an empty
form to `PassengerSearch_Result.aspx`. So a scripted sweep is: GET the form for its `__VIEWSTATE`,
POST the search, then POST empty to `PassengerSearch_Result.aspx` and parse. Session cookies carry
the query. Results are paginated at 20, so a bare surname sweep truncates — use given names for
anything specific.

---

## 10 September 2026 — the publication rules changed, and the focus sharpened

**Living-person suppression switched off.** The inherited Falco rule (a living person is named and
carries nothing else) was catching **416 of 599 people**, including the whole undated Piedimonte
Etneo cluster, because its test reads "no death recorded" as "possibly alive". In a tree reaching
1697 that is wrong far more often than it is right — only **69 people** in this tree have a death
recorded anywhere. It is now a switch (`SUPPRESS_LIVING`), not a deletion.

**Replaced by a date rule.** *Dates are withheld for anyone who would be 80 or younger today and
whose death is not recorded* — **134 people**. Names, places, families, photographs and records are
all published; only dates are held back, and they are stripped in the build rather than hidden by the
page, so they are not in the HTML. Anyone the tree records as dead keeps their dates: Mary Rosa Mazza
died at sixteen, and an archive that will not say so is not telling the truth about this family.
Boundary verified — born 1946 (age 80) withheld, born 1945 (age 81) shown, zero leaks in the JSON.

### The ancestors of the two children, counted

62 people across 10 generations, against 2,046 possible:

| Gen | Who | Found | Possible | % |
|---|---|---|---|---|
| 1 | parents | 2 | 2 | 100 |
| 2 | grandparents | 4 | 4 | 100 |
| 3 | great-grandparents | 4 | 8 | 50 |
| 4 | 2× great | 8 | 16 | 50 |
| 5 | 3× great | 15 | 32 | 47 |
| 6 | 4× great | 12 | 64 | 19 |
| 7 | 5× great | 7 | 128 | 5.5 |
| 8 | 6× great | 6 | 256 | 2.3 |
| 9 | 7× great | 2 | 512 | 0.4 |
| 10 | 8× great | 2 | 1024 | 0.2 |

Half of the missing half at generation 3 is the **D'Arcy** side, through the children's mother,
carried here only as far as her parents — that family has its own research and is not duplicated.

### The names, compared

**Mazza — 120 bearers, 6 descent groups, no record joining them.**

| Group | People | Component | Span | Town |
|---|---|---|---|---|
| 1 | 26 | 1 | 1879–1952 | Brisbane / Piedimonte Etneo — **the line to the children** |
| 2 | **86** | 2 | 1850–1885 | Piedimonte Etneo — headed by a **Rosario Mazza b. 1850** |
| 3 | 5 | 2 | undated | — |
| 4–6 | 1 each | 8, 9, 10 | undated | fragments joined to nothing |

**Arena — 39 bearers, ONE unbroken family**, 1821–1937, all of Scilla.

That contrast is the finding. It is not that the Arena were better recorded: *Arena* entered this
archive through one household somebody had worked on, and *Mazza* entered as a surname. **The name a
family is known by tells you least about it** — and group 2's Rosario Mazza, born 1850 in the same
small town as Salvatore, remains the highest-value join in the archive.

---

## 10 September 2026 — two more merge bugs, found from a grave in New Jersey

Chasing the three Polistena buried at **Arneytown, New Jersey** turned up a duplicate the build had
refused to merge:

> **Joseph A Polistena** (b. 1917) and **Joseph Polistena** (b. 1916) — same parents (Giuseppi
> Polistena & Giuseppa D'Ascoli), same wife (Santa Polistena), **the same full death date,
> 15 February 2012**, and the same grave. One man.

The merge rule keyed on the **exact normalised name**, so a **single middle initial** defeated it
entirely. The same bug was hiding **Michael Mazza / Michael Rocco Mazza** — same parents, the same birth year — which is the very duplicate that was spotted by hand on the first pass of this archive and
then quietly refused by the code.

**The fix.** Names are compared a second time at a looser key — *surname plus first forename*, middle
names and initials dropped. Because that test is weaker, the corroboration required is stronger:

- an identical **full** death date (day, month and year); **or**
- identical parents **and** identical spouse; **or**
- the same birth year **plus** identical parents or identical spouse.

A shared surname and forename alone still prove nothing. Dry-run across all 614 exported individuals,
the widened rule finds **exactly two** further people — the two above — and no false positives.
Duplicates merged: 15 → **17**. People: 599 → **597**.

**The lesson worth keeping**: the first rule was written to stop over-merging, and it did. It then
under-merged in the one shape it could not see. Both failures come from treating *the name string* as
the unit — the unit is the person, and the evidence for identity is the family and the dates around
them.

---

## 10 September 2026 — the 1879 register read, and a useful null

**Antenati came back.** Method note first, because it has changed since the Falco work:

- The **HTML pages remain Cloudflare-blocked to curl** (403), so search and record pages need the browser.
- The **IIIF images now serve directly to curl** with a `Referer: https://antenati.cultura.gov.it/`
  header. The Falco note recorded them as blocked from curl *and* the browser, readable only inside
  the Mirador viewer. They are not any more. **Reading a register is now an ordinary download.**
- **Rate limiting is severe and it is on the HTML, not the images.** Eight rapid same-origin fetches
  produced a blanket 403 across the whole site — including the home page — that took well over
  twenty minutes to clear, and a second burst re-triggered it. Navigate slowly; fetch images freely.

### Piedimonte Etneo has no name index

`/search-nominative/?cognome=Mazza&localita=Piedimonte Etneo` returns *"Nessun risultato trovato"*
with the explanation that only part of the registers are indexed. Same as Arienzo. Images only.

### The volume

**Piedimonte Etneo, Stato civile italiano, Nati 1879** — Archivio di Stato di Catania, segnatura
8956, ark **`an_ua83492`**, **81 images**. Two acts to an image (act 126 on image 54, act 167 on
image 74), an **alphabetical Indice Annuale on pages 72–73** (images 79–80), back cover on 81.
A **supplement volume** exists: segnatura 8957 suppl. 2, ark **`an_ua83493`** — not yet read.

### The finding: a null

The M section of the annual index carries twenty-three entries and **exactly two Mazza**:

> **Mazza Rosaria — act 167** · **Mazza Venerio — act 205**

**There is no Salvatore Mazza in the 1879 births of Piedimonte Etneo.**

The index covers the whole year including acts filed in the supplement, which is why act 205 appears
there although the main volume stops around act 175.

### Act 167, transcribed

> L'anno milleottocentosettanta**nove**, addì **ventinove** di **Ottobre**, a ore antimeridiane nove
> e minuti venticinque… è comparso **Mazza Pasquale**, di anni **cinquanta**, **bracciante**,
> domiciliato in Piedimonte Etneo… alle ore antimeridiane sei e minuti trenta del dì **ventotto**…
> nella casa posta in **Via Terremorte** al numero senza, da **Greco Concetta, industriosa, sua
> moglie, seco lui convivente**… è nato un bambino di sesso femminino… a cui dà il nome di **Rosaria**.

A marginal note added in 1903: she **married Giuseppe Monforte, son of the late Salvatore, on
26 April 1903**.

So there is a **second Mazza household at Piedimonte Etneo**: **Pasquale Mazza** (b. c. 1829, a
day-labourer) and **Concetta Greco**, of **Via Terremorte**. It is not Rosario's, and it does not
join the line — but it is the **first Italian record this archive has read for any Mazza**.

### What the null means

Salvatore Mazza's birth — "1879, Piedimonte Etneo" — is now **disputed**: asserted in the family
record, unsupported by the register that should contain it. Three live possibilities, in order:

1. **The year is wrong.** The tree's 1879 carries no source. 1875–1885 are all digitised.
2. **The town is wrong.** He died at *Catania*; the family also appears at **Mascali** and **Giarre**.
3. **He is in the supplement**, `an_ua83493`, which holds the late and irregular registrations.

Until one of those is settled the head of the Mazza line stays where it was — a man called Rosario
about whom exactly one thing is known.

---

## 10 September 2026 — all three follow-ups run, all three empty

David asked for the three routes out of the 1879 null to be taken together. They were, and none of
them found Salvatore Mazza.

### 1. The 1879 supplement — act 205 read

**`an_ua83493`**, segnatura 8957 suppl. 2, **18 images**, acts ~183–218 at two to an image. The main
volume ran out of pages around act 175; the annual index covers both books, which is why act 205 is
indexed in one and written in the other.

> **Act 205.** L'anno milleottocento **settantanove**, addì **quattordici** di **Dicembre**… è
> comparso **Mazza Salvatore**, di anni **trentaquattro**, **bracciante**, domiciliato in Piedimonte
> Etneo… del dì **dodici**… nella casa posta in **Via Terremorte** al numero senza, da **Greco
> Concetta, industriosa, sua moglie**… è nato un bambino di sesso mascolino… a cui dà il nome di
> **Venerio**.
> Witnesses: **Mazza Antonino**, 35, bracciante; **Morabito Angelo**, 38, bracciante.
> Marginal note: married **Rosaria Greco di Carmelo**, 16 November 1908.

### 2. The surrounding years at Piedimonte Etneo

| Year | Ark | Mazza births in the annual index |
|---|---|---|
| 1877 | an_ua83490 | **Antonino** (act 164), **Grazia** (act 168) |
| 1878 | an_ua83491 | **none** |
| 1879 | an_ua83492 / 83493 | **Rosaria** (167), **Venerio** (205) |
| 1880 | an_ua83494 | **Gaetano** (act 66) |
| 1881 | an_ua83495 | **none** |

### 3. The neighbouring comuni

- **Mascali 1879** (`an_ua81758`, 85 images) — **no Mazza in the index at all.**
- **Giarre 1879** (`an_ua80924`, 128 images) — **no Mazza in the index at all.**

### What was found instead: three Mazza men on one street

The two 1879 acts, read in full, document a Mazza kindred of **day-labourers on Via Terremorte**:

| | Born about | Trade |
|---|---|---|
| **Mazza Pasquale**, 50 in Oct 1879 | c. 1829 | bracciante |
| **Mazza Salvatore**, 34 in Dec 1879 | c. 1845 | bracciante |
| **Mazza Antonino**, 35 in Dec 1879 (witness) | c. 1844 | bracciante |

**None of them is Rosario.**

### An oddity left standing

Pasquale (50) and Salvatore (34) each declare a child born on **Via Terremorte** to a wife named
**Greco Concetta**, **six weeks apart** — 28 October and 12 December 1879. One woman cannot have
borne both. Either they are two women of the same very common name married to two Mazza men on one
street (brothers or cousins — entirely ordinary in a Sicilian town), or one act has been misread.
Both plates are published so anyone can check.

### The live hypothesis now

There **is** a Salvatore Mazza of Piedimonte Etneo, a bracciante of Via Terremorte born about
**1845** — but he is a *father* in 1879, not a newborn. The tree may have a **generation
compressed**. What would settle it is a **marriage act**, which names both fathers.

Remaining: PE 1875, 1876 and 1882 onward; the PE marriage registers; the acts behind index entries
164, 168 and 66; and Catania, where Salvatore died in 1929.

### Method addendum

Nine indexes across three comuni cost **~14 browser navigations and no register read-throughs**,
because every volume carries an alphabetical *Indice Annuale* in its last pages. The working recipe:

1. Browser once per volume to lift the container id from the live DOM.
2. `tools/manifest.py <container>` — the manifest serves fine to **curl**.
3. `tools/index_sheet.py <imageId>` — crops the four index columns server-side via IIIF `pct:` and
   stacks them into one readable sheet. The index is normally at **n−2** or **n−3**.
4. Calibrate act → image on any one page (**two acts per image**), then crop the act.

**Watch for conservation sheets.** Several of these scans have a black card laid over half the
opening, hiding whole columns — 1878's M section is only readable because it falls on the *other*
index page.

---

## 10 September 2026 — items 1–5: Rosario found, and a generation above him

David asked for the five Piedimonte Etneo follow-ups to be run together. Salvatore is still missing.
Everything else changed.

### The key act: marriage 5 of 1876

**Piedimonte Etneo, Matrimoni 1876, atto 5** (`an_ua83397`, image 7) — 16 January 1876, 7.05 p.m.

> 1° **Mazza Salvatore**, di anni **trentaquattro**; **bracciante**, nato in Piedimonte Etneo,
> residente in Piedimonte Etneo, **figlio di Venerio**, residente in Piedimonte Etneo, **e di
> Cavallaro Domenica**…
> 2° **Sciacca Concetta**, di anni **diciannove**; contadina, nata in Piedimonte Etneo, **figlia del
> fu Antonino**… **e di Greco Rosaria**.

**VENERIO MAZZA × DOMENICA CAVALLARO** — a couple of the 1810s–20s, the earliest Mazza this archive
can name from a document, and **entirely absent from Michael Mazza's family tree**.

It also explains a name: three years later Salvatore's son is christened **Venerio**. In Sicily the
first son takes the paternal grandfather's name. **The custom and the document agree.**

### Rosario Mazza, documented at last

| | |
|---|---|
| **Rosario Mazza** | aged **31** in Oct 1877, **32** in May 1880 → born **c. 1846–48**, *bracciante* |
| wife | **Leonarda Bonaccorso** (contadina / industriosa) |
| sons | **Orazio**, 21 Oct 1877 (act 168) · **Gaetano**, 5 May 1880 (act 66) |
| streets | via Grotta Nicodemo (1877) · Via S. Basilio (1880) |

The archive carried Rosario as a name with one asserted fact. He now has an age, a trade, a wife,
two sons and two streets.

### Three households, from six acts

| Father | Born | Wife | Children | Streets |
|---|---|---|---|---|
| **Pasquale Mazza** | c. 1829 | **Concetta Greco** | Antonino (1877/164), Rosaria (1879/167) | via Cappello Campagna → Via Terremorte |
| **Salvatore Mazza** | c. 1841–45 | **Concetta Sciacca** | Venerio (1879/205) | Via Terremorte |
| **Rosario Mazza** | c. 1846–48 | **Leonarda Bonaccorso** | Orazio (1877/168), Gaetano (1880/66) | via Grotta Nicodemo, Via S. Basilio |

Plus **Mazza Antonino, 35** (b. c.1844) witnessing act 205 — a fourth adult Mazza man. Pasquale,
Antonino, Salvatore and Rosario were born c.1829, c.1844, c.1845 and c.1846: **the last three within
two years of each other, which is what brothers look like.**

### The join to the hundred and ten

The tree's second component is headed by **Rosario Mazza b. 1850**, and among his children it lists
an **Orazio**. The register gives **Rosario Mazza b. c.1846–48** of the same town whose son is
**Orazio**. Right man, right decade, right town, right child's name — **far stronger than a shared
surname, and still not proof**: the tree dates Orazio to 1883, the register to 1877.

**What closes it: Rosario's own marriage act.** If his parents are Venerio Mazza and Domenica
Cavallaro, he and Salvatore are brothers and the whole kindred is one family. **Not in the 1875 or
1876 marriage registers** — both read — so **1874 or earlier**.

### Two corrections

1. **The index is not the act.** The 1877 index lists act 168 as *Mazza Grazia*; the act says
   **Orazio**, a boy. An index is a clerk's abstract and it can be wrong.
2. **A misreading of mine, caught by a second document.** From act 205 alone this archive gave
   Salvatore's wife as *Greco Concetta*, producing an absurdity — two women of that name on one
   street bearing children six weeks apart. The 1876 marriage index settles it: Salvatore married
   **Concetta Sciacca**. Pasquale is the one married to Concetta Greco, confirmed twice.
   **The absurdity was the tell.**

### Also found

- **1882**: Mazza Pietro (act 24) and Mazza Santo (act 75) — fathers not yet read.
- Marriage volumes exist at Piedimonte Etneo from **1866** (`an_ua83386` onward).

### Method

Volumes run **two acts per image at 1879 but three at 1877** (two on the left page, one on the
right), so the act→image mapping must be **calibrated per volume** — `tools/act_locate.py` stacks
the left margins of four images so one look establishes the offset. `tools/build_acts.py` turns the
transcribed acts into households; key households on **names only**, since a clerk may call the same
woman *contadina* one year and *industriosa* the next.

---

## 10 September 2026 (later) — the father named, and a correction

**Correction first.** The previous entry gave Salvatore Mazza's father as **Venerio**, read from
atto 5 of 1876, and inferred that Salvatore's son *Venerio* (1879) was named for his paternal
grandfather in the ordinary Sicilian way. **Both were wrong.**

**Matrimoni 1874, atto 26** (`an_ua83395`, image 24), 19 July 1874, spells the name out in full:

> …sono comparsi **Antonino Mazza**, di anni **trentuno**, bracciante, qui nato, domiciliato e
> residente, **figlio d'Innocenzio**, bracciante, **e di Domenica Cavallaro**, industriosa, ivi
> domiciliata — e **Rosa Raiti**, di anni **venti**, industriosa, qui nata… figlia di **Giuseppe**,
> bracciante, e di **Agata Pennisi**, industriosa.
> Witnesses: **Angelo Russo fu Venero**, 40, bracciante; **Felice Russo fu Angelo**, 60, bracciante.

Magnified, atto 5 of 1876 reads **«…o di Senzio…»** — the standard Sicilian contraction of
**Innocenzio**, not *Venerio*. The two acts agree; the first reading did not.

**The naming inference is withdrawn.** Where the name *Venerio* comes from is now open — the
Cavallaro side, a godparent, or a generation nobody has reached.

### What is now established

**INNOCENZIO MAZZA × DOMENICA CAVALLARO**, a couple of the 1810s–20s, both recorded as living at
Piedimonte Etneo in the 1870s. Two documented sons:

| Son | Age at marriage | Born | Married | Act |
|---|---|---|---|---|
| **Salvatore Mazza** | 34, Jan 1876 | c. 1841 | **Concetta Sciacca**, 19, *fu Antonino Sciacca × Rosaria Greco* | Matrimoni 1876, atto 5 |
| **Antonino Mazza** | 31, Jul 1874 | c. 1843 | **Rosa Raiti**, 20, *Giuseppe Raiti × Agata Pennisi* | Matrimoni 1874, atto 26 |

**Salvatore and Antonino are brothers** — two independent acts, two years apart, naming the same
mother. This is the first proved sibling relationship in the Sicilian line.

Note also **Raiti**: a surname that appears in the tree's unjoined 110-person cluster.

### Rosario is still unattached

Rosario Mazza (b. c. 1846–48, × Leonarda Bonaccorso) does **not** appear in the marriage indexes for
**1873, 1874, 1875 or 1876** — 1874 has only Antonino, 1876 only Salvatore. So either he married
**1872 or earlier**, or **in his bride's comune**, which is the commoner practice. Bonaccorso is a
Catania-area name; Fiumefreddo, Calatabiano, Linguaglossa and Castiglione are the neighbours to try.

**Alternative route:** Rosario's own **death act** would name his parents, and death registers carry
the same alphabetical annual index. That is probably cheaper than sweeping six comuni of marriages.

### Method note

**Conservation cards are the real obstacle**, not Cloudflare. Black cards laid across an opening hide
whole columns in the 1873 and 1874 index scans and in several act pages. The workaround is to crop
the *other* half of the opening: act 26's left column is buried, but the same text runs again in the
right-hand column, and `pct:52,44,46,40` recovered it in full.

**And magnify before trusting a forename.** «Senzio» at full-page scale looked like «Venerio». One
IIIF crop at `pct:40,17,34,10` settled it.

---

## 10 September 2026 — the Queensland register: Michele was his brother

**Source: `familyhistory.bdm.qld.gov.au`** — the Registry's historical index. Free, no account,
deaths to 1996, marriages to 1951, births to 1926. **Every birth and death entry names both parents,
and the form will search on a PARENT'S name.** That makes it a reconstruction tool rather than a
lookup: search the father, get the children.

### Michele Mazza, answered

> **Michali Mazza** · death registration **14 November 1926** · **1926/C/3983** ·
> father **Salvatori Mazza** · mother **Maria Lecota**

*Lecota* is the index's rendering of **Nicotra**. The same father-search returns:

> **Rosario Mazza**, born **1899** · died **19 March 1986** · **1986/2455** ·
> father **Salvatore Mazza** · mother **Maria Concetta Nicotra**

Same couple, spelled properly. So **Michele Mazza was a son of Salvatore Mazza and Maria Nicotra —
Sebastiano's elder brother.** He came out alone at sixteen, on the *Palermo*, and was dead within
nineteen months. **Twenty-four years later the family followed him to the port he had landed at.**
The registration code **C** means a country event: he did not die in Brisbane.

### Three more confirmations

| Registration | What it proves |
|---|---|
| **Maria Nicotra Mazza**, d. 24 Sep 1963, 1963/B/61348, father **John Nicotra**, mother **Venera Cassaneti** | The tree's parentage for her, exactly. Matches her Nudgee interment of 25 Sep 1963, plot V-0044. |
| **Mary Rosa Mazza**, d. 3 Aug 1968, 1968/B/936, father **Sebastiano Mazza**, mother **Domenica Postamo** | Sebastiano × Domenica, and their daughter, who was sixteen. Matches Nudgee V-0165. |
| **Maria Mazza** m. **Rosario Coco**, 2 Dec 1939, 1939/C/4207 | Closes this archive's Nudgee identification of "Maria Coco, 1922–2012" as Maria Mazza. |

Also **Rosario Mazza m. Annie Vergina Di Mauro, 8 Jan 1949** (1949/B/20688) — not in the tree, and
unresolved against the Angela buried beside him at Nudgee.

### Salvatore Mazza and Maria Concetta Nicotra — the household now documented

| Child | Born | Died |
|---|---|---|
| **Rosario** | 1899 | 19 Mar 1986, Brisbane |
| **Michele** | c. 1909 | 14 Nov 1926, Queensland |
| **Sebastiano** | 1920 | 2 Apr 2002, Brisbane |
| **Maria** | 1922 | m. Rosario Coco 1939; d. 2012 |

### And the way in to Salvatore's own birth

Salvatore is still absent from six years of the Piedimonte Etneo register. But **Rosario was born in
1899**, and an Italian birth act states the declaring father's **age**. Find **Piedimonte Etneo,
Nati 1899, the Rosario Mazza act** and it dates Salvatore to within a year or two — turning a blind
sweep into a single lookup. **That is the next Antenati target.**

### Method

Search the **parent**, not the person, when hunting siblings. The index spells names as the clerk
wrote them — *Michali*, *Salvatori*, *Lecota*, *Postamo* — so search loosely and expect the surname
you want to be mangled. Images are paid; none were bought, and none were needed.

---

## 10 September 2026 — Arneytown: one soldier, one grave

**Source: the VA's Nationwide Gravesite Locator** (`gravelocator.cem.va.gov`). Free. The search form
POSTs to `/ngl/result` with `lastName`, `firstName`, `middleName`, each with an `…Opt` matching mode,
plus optional `cemetery` and birth/death month and year — so it can be driven directly.

The family tree places **three** Polistena at the Brigadier General William C. Doyle Veterans
Memorial Cemetery, Wrightstown, New Jersey. The register holds **two people in one plot**:

> **POLISTENA, JOSEPH** — **PFC US ARMY**, **World War II** — 29 January 1917 – 15 February 2012 —
> **Section O3, Site 8647**
> **POLISTENA, SANTA** — 17 December 1920 – 8 September 2008 — **Section O3, Site 8647** —
> *"WIFE OF POLISTENA, JOSEPH"*

**Joseph Polistena served as a Private First Class in the United States Army in the Second World
War.** That is the service that earned the plot; Santa is buried with him as his wife.

### Two things it settles

1. **The tree's "Joseph A Polistena" and "Joseph Polistena" are one man** — which is exactly what
   this build's middle-initial merge rule concluded from the shared full death date, *before* the VA
   confirmed it. The rule was right, and now it is corroborated by an independent record.
2. **Santa's death is 8 September 2008, not 9 August.** The tree read the American **09/08/2008**
   day-first. **That is the second date-format error found in this archive today**, after Venera
   Cavallaro's 9 June / 6 September. Both are the same failure in opposite directions, and both were
   caught by a second source rather than by inspection.

**Standing warning for this archive:** it draws on Australian, Italian and American records at once,
and those three traditions write dates differently. Any date that looks a month or two out is a
transposition until proved otherwise.

---

## 10 September 2026 (later still) — eight years clear, and the wall

### PE births 1875 and 1876 read

| Year | Mazza births |
|---|---|
| 1875 | **Mazza Giovanni** (act 64) |
| 1876 | **Mazza Grazia** (41), **Mazza Domenica** (142) |

**No Salvatore.** With 1877–1882 already read, that is **eight consecutive years of the Piedimonte
Etneo birth register with no Salvatore Mazza in them**, plus Mascali and Giarre for 1879.

*Caution on the 1876 "Grazia":* the 1877 index miscopied an **Orazio** as *Grazia*. Index readings of
that name are not safe until the act is read.

### The wall: what Antenati does NOT hold for Piedimonte Etneo

| Series | Coverage |
|---|---|
| Nati, *Stato civile della restaurazione* | 1860–1865 (an_ua72404+) |
| Nati, *Stato civile italiano* | 1866–1885 (an_ua83479+) |
| **Matrimoni** | **1866–1893 only** (an_ua83386–83414) |
| Nati 1898–1900 | **not digitised** — "Nessun risultato trovato" |

**This closes both of the good routes.** Salvatore married Maria Concetta Nicotra about **1897**;
their son Rosario was born **1899**. Either act states Salvatore's age. **Neither is on Antenati.**
They must be ordered from the **Archivio di Stato di Catania** or requested from the **comune of
Piedimonte Etneo**.

### A negative worth recording: the 1875 Maria Nicotra is someone else

The 1875 index carries **Nicotra Maria, act 34**, and the tree gives Salvatore's wife as Maria
Nicotra born 1875 at Piedimonte Etneo. The act was read:

> …è comparso **Alfio Nicotra**, di anni **sessantotto**; bracciante… nella casa posta in **via San
> Basile**… da **Angela Previtera sua moglie**, giornaliera… è nato un bambino di sesso femminino…
> a cui dà il nome di **Maria**.
> Margin: married **Giuseppe Nicito fu Vincenzo**, 19 July 1911.

Daughter of **Alfio Nicotra (b. c. 1807) and Angela Previtera** — not of **John Nicotra and Venera
Cassaneti**, whom the Queensland death register names as our Maria's parents. **Different woman.**
Two Maria Nicotra born in one small town within a few years is exactly what this archive keeps
running into.

Worth noting anyway: the Nicotra of act 34 lived on **via San Basile** — the same street as Rosario
Mazza in 1880.

### Where this leaves it

The Sicilian line is now **documented back to Innocenzio Mazza × Domenica Cavallaro** through
Salvatore (b. c.1841) and Antonino (b. c.1843) — but **the Salvatore who married Maria Nicotra and
fathered Rosario (1899), Michele (c.1909), Sebastiano (1920) and Maria (1922) is a different, younger
man**, and he is in none of the digitised registers.

**The tree's dates are the weak link, not the search.** This archive has now corrected the tree on
Domenica Prostamo's birth, Antonio Micale's, Venera Cavallaro's death and Santa Polistena's death.
A birth year with no source behind it is a family estimate until a record says otherwise — and
"Salvatore Mazza, born 1879" has no source behind it.

---

## 10 September 2026 — SALVATORE FOUND. The Mazza name line goes back to Mariano.

**FamilySearch came back**, and its full-text search over Piedimonte Etneo did in twenty minutes what
eight Antenati registers could not.

### Why Antenati alone could never have found him

FamilySearch holds Piedimonte Etneo material Antenati does not: **parish registers** (Baptism,
Marriage, Death Certificate, Confirmation — undated series), **marriage proclamations 1896**, and
civil series running **1909–1924, 1911–1920, 1912–1921, 1921–1929, 1922–1929**. Antenati's marriages
stop at 1893 and its births at 1885.

Endpoint, exactly as `familysearch-fulltext-method` records it:

```
/service/search/fulltext/search?count=25&m.defaultFacets=on&m.queryRequireDefault=on
  &offset=0&q.anyPlace=Piedimonte%20Etneo&q.text=Mazza%20Nicotra
```

Each hit returns `content.textDocument` — the full machine transcription of the page. Mine it with a
regex and keep the context.

### Three records that converged

**1. The parish marriage, 25 April 1898** (Latin):

> …pro matrimonio contrahendo inter **Salvatore Mazza filium Rosarii et Leonarda Bonanno** sponsum ex
> una parte et inter **Maria Nicotram filiam Joannis et Venera** … sponsam ex altera.

**2. The civil death act, Piedimonte Etneo, Morti 1929, atto 9**, declared 20 September 1929:

> …è morto **Mazza Salvatore di anni cinquantasei**, contadino, residente in questa Frazione **Vena**,
> **nato in questo Comune**, **da fu Rosario** già contadino… **e da Bonanno Leonarda**, contadina…
> **Marito di Nicotra Maria**. — in **Contrada Grotta Nicodemo**.
> Declarants: Pennisi Michele, 62, of Linguaglossa; **Mazza Giovanni, 54** — almost certainly the
> Mazza Giovanni of the 1875 index, act 64, and therefore Salvatore's brother.

Aged 56 on 19 September 1929 ⇒ born **late 1872 or early 1873**. That is what pointed at the volume.

**3. THE BIRTH ACT — Piedimonte Etneo, Nati 1873, atto 3** (`an_ua83486`, images 3–4):

> L'anno milleottocentosettantatre nel giorno **sei** [Gennaro]… è comparso **Rosario Mazza DI
> MARIANO**, di anni **ventotto**, bracciante, qui domiciliato… un bambino di sesso maschile… nato
> **il giorno cinque corrente Gennaro** alle ore sette antemeridiane, dalla di lui moglie **Leonarda
> Bonanno di Gaetano**… **Contrada Terremorte**… al quale figlio dichiara di dare il nome di
> **Salvadore**.
> Witnesses: Pasquale Pagano di Natale, 21; Salvadore Calì fu Rosario, 23, braccianti.

### The Mazza name line, as it now stands

| Gen | | |
|---|---|---|
| 1 | **Mariano Mazza** | b. c. 1815–20. Named only as Rosario's father. |
| 2 | **Rosario Mazza** | b. c. 1844–45 (28 in Jan 1873, 31 in Oct 1877, 32 in May 1880) × **Leonarda Bonanno di Gaetano** |
| 3 | **Salvatore Mazza** | **b. 5 January 1873**, Contrada Terremorte — **d. 19 September 1929**, frazione Vena × **Maria Nicotra**, m. 25 Apr 1898 |
| 4 | **Sebastiano Mazza** | b. 22 Oct 1920 – d. 2 Apr 2002. The *Toscana*, 1949. |
| 5–7 | Frank · Michael Rocco · **the two children** (not named) | dates withheld |

**Four generations this morning, seven tonight**, and every Sicilian step is a document.

### Two corrections to the family tree

- **Salvatore was born 1873, not 1879** — six years out, which is exactly why eight consecutive
  registers came back empty.
- **He died at Piedimonte Etneo, not Catania.**

### A correction to THIS archive

The mother's surname. My direct readings of the 1877 and 1880 birth acts gave **Bonaccorso**. The
1873 birth act, the 1898 parish marriage and the 1929 death act all give **Bonanno**. Three sources
against two readings: **Bonanno is probably right and I misread twice.** Recorded as Bonanno with the
variance stated.

### What it does to the hundred and ten

The tree's unjoined cluster is headed by a **Rosario Mazza b. 1850** and contains a **Mariano Mazza**.
The register gives **Rosario b. c. 1844 whose father was Mariano**. That is a *second* independent
correspondence on top of the Orazio one. **Still not the joining document** — that would be Rosario's
own marriage act, naming Mariano with an age and a wife.

### Method

**Work from a different record, not a deeper sweep.** Eight registers were read on the strength of one
undocumented year in a family tree. What broke it was the Queensland death index → the parish marriage
→ the civil death act, each naming Salvatore's parents, until three records converged on a birth year
and the register could be opened at the right page.

---

## 10 September 2026 — THE HUNDRED AND TEN, JOINED

The archive's largest open question, closed the day it opened.

### The five records

| Record | What it says |
|---|---|
| **Nati 1873, atto 3** | Salvatore Mazza b. 5 Jan 1873, Contrada Terremorte, to **«Rosario Mazza DI MARIANO», 28**, and **Leonarda Bonanno di Gaetano** |
| **Marriage proclamation 1898** | Mazza Salvatore, **25**, son of **Rosario, 53**, and **Bonanno Leonarda** — marries Nicotra Maria, 22, daughter of Giovanni, 50, and **Monti Venera** |
| **Marriage proclamation 1902** | Mazza **Giovanni, 27**, son of **Rosario, 55**, and **Bonanno Leonarda** — marries Costanzo Maria, 20 |
| **Marriage proclamation 1910** | Mazza **Ignazio, 23**, son of **Rosario, 65**, and **Bonanno Leonarda** — *both parents present and consenting* — marries Strano Concetta, 21 |
| **Nati 1877 atto 168 · Nati 1880 atto 66 · parish baptism** | **Orazio** (1877), **Gaetano** (1880) and **Santo** (c. 1882) to the same couple |

Rosario's age across six records: **28 (1873), 31 (1877), 32 (1880), 53 (1898), 55 (1902), 65 (1910)**
— one man, born about **1845**.

### The match

The tree's unattached **Rosario Mazza b. 1850** has a wife called **Leonarda** with no surname, and
three sons: **Orazio, Ignazio, Giovanni**. The register gives **Rosario × Leonarda Bonanno** six sons,
three of them **Orazio, Giovanni, Ignazio** — and a fourth, **Salvatore**, who is Michael Mazza's
great-great-grandfather.

**And the name that seals it:** Salvatore's act calls his father *«Rosario Mazza di Mariano»*. The
tree's hundred and ten contain a **Mariano Mazza** — a **son of Orazio**. Under the Sicilian naming
custom that is exactly what Orazio's boy would be called if Orazio's grandfather was Mariano.
*(This time the reading was checked twice; the «Venerio» inference earlier today was withdrawn for
exactly this reason.)*

### What it did to the archive

- Components: **14 → 10**. Main component: **479 → 581 people**.
- Mazza descent groups: **6 → 3**; the largest is now **110 people, 1850–1952, Piedimonte Etneo to Brisbane**.
- **106 of the 110 descend from Orazio alone.**
- They are the families of **Michael Rocco Mazza's great-great-uncles**.

### The mechanism: documented joins

The automatic merge rules require evidence **inside** the export — a shared birth year, or the same
family standing around a person. They would never have made this join, and they were right not to:
an earlier build fused four undated Rosario Mazza on the name alone and manufactured a pedigree.

So this join is **declared**, in `data/documented-joins.tsv`, with its citation, applied after the
automatic rules as an explicit override, and published in full.
**An automatic merge is a rule; a documented join is an argument, and an argument has to be
published so it can be attacked.**

**What would overturn it:** Rosario's own marriage or death act naming a father who is not Mariano —
or a second Rosario Mazza of Piedimonte Etneo, born about 1845, married to a second Leonarda Bonanno,
with sons of the same four names.

### A loose end

The 1898 proclamation gives Maria Nicotra's mother as **Monti Venera**; the Queensland death register
gives **Venera Cassaneti**. One of them is wrong, or she is recorded under two names. Unresolved.

### Also worth chasing

- **Gaetano (1880)** and **Santo (c. 1882)** are Rosario's sons and are **not in the family tree at all**.
- **Mazza Veneranda, daughter of Salvatore and Maria Nicotra, married Mariano Cavallaro on 1 October
  1920** — another sibling of Sebastiano, and very likely the link to the Brisbane Cavallaro.

---

## 10 September 2026 — items 2, 1, 4 and 5

### 2. THE 1697 AUDITED — and it does not survive

The archive's largest claim was **nine generations of Prostamo to 1697**. FamilySearch's Briatico
full text (1880–1910, Catanzaro collection **2043789**; Calabria collections **M9J1-9RW** deaths,
**M9J1-S99** births, **M9J1-SHC** marriages) documents **two generations and no more**:

> **Marriage proclamation, 16 January 1886 / marriage, 21 May 1887, Briatico.**
> è comparso **Prostamo Alfonso**, di anni **ventiquattro**, **MARINARO**, residente in Briatico,
> **figlio del fu Domenico**, Marinaro, residente in vita in Briatico, e di **Ventrice Giovanna**,
> Filatrice… È pure comparsa **Melluso Caterina**, di anni **ventuno**, contadina, figlia di **Leone**…
> «la copia dell'atto di morte di **Prostamo Domenico**, genitore dello sposo»… «È altresì comparsa la
> genitrice dello sposo **Ventrice Giovanna**, la quale dona il suo pieno consenso».

| Gen | | Standing |
|---|---|---|
| 1697 Franco Antonino · 1726 Antonino · 1760 Pasquale · 1785 Antonino | | **UNTESTED — no source at all** |
| **Domenico Prostamo** | *marinaro*, dead before Jan 1886, × Giovanna Ventrice | **DOCUMENTED** |
| **Alfonso Prostamo** | b. **c. 1862** (24 in Jan 1886, 25 in May 1887), *marinaro*, × Caterina Melluso 21 May 1887 | **DOCUMENTED — tree says 1858, four years out** |

**They were sailors, not farmers** — both Alfonso and Domenico are *marinari*, which the tree does not
record and which is exactly what a Tyrrhenian coastal family should be.

**The four generations above Domenico are not merely unproved — they are not testable online.**
Civil registration starts 1809; FamilySearch's Briatico corpus starts 1880; and the **1783 Calabrian
earthquake** destroyed archives across the province. The site now says
*documented to Domenico Prostamo, asserted for four generations above him.*

### 1. MARIANO — done, from a death act rather than a marriage

> **Piedimonte Etneo, Morti, 15 November 1924, frazione Presa.** …è morto **Mazza Rosario di anni
> settantanove**, contadino… Contrada **S. Basilio**… **da fu Mariano già contadino**… **e da fu
> Catalano Maria già casalinga**… **Marito di Bonanno Leonarda**.

**MARIANO MAZZA × MARIA CATALANO** — generation one now has a couple, both dead by 1924.
**Rosario Mazza: b. c. 1845, d. 15 November 1924, aged 79.** His age is now attested **seven** times
— 28 (1873), 31 (1877), 32 (1880), 53 (1898), 55 (1902), 65 (1910), 79 (1924) — and every one agrees.

I went looking for his marriage; his death act gave the same information and his own death besides.
**Worth remembering: a death act names parents too, and is often easier to find than a marriage.**

### 4. SCILLA — FamilySearch does not hold it; Antenati does

Four searches place-matched to Scilla returned **zero** records whose `recordPlace` contains Scilla —
the apparent 1866–1928 coverage was the region flooding in through weak place-weighting, exactly as
`familysearch-fulltext-method` warns. **FamilySearch's Calabrian full text is concentrated on
Catanzaro / Vibo Valentia, not Reggio Calabria.**

**Antenati does hold Scilla**: Archivio di Stato di Reggio Calabria, **57 volumes**, 39 in the Stato
civile italiano series, births from **1850** (`an_ua2002898` onward). The Arena and Polistena sweep is
therefore an Antenati job and remains to be done. Targets: Giuseppe Arena b.1892, Giovanni Arena
b.1870, Rocco Arena b.1861, Orazio Arena b.1821; Giovanni Polistena b.1883, Antonio Polistena,
Giovanna Pontillo; Michele Donato b.1851.

### 5. THE SHIPS — blocked

NAA RecordSearch returned *Session expired* and an exception page on every entry point tried. Nine
crossings remain unnamed. FindMyPast still has until **16 September**.

### Method: the collection filter is what makes full text usable

Without `c.collectionId=on&f.collectionId=<CID>` the `q.anyPlace` term is only weakly weighted and
results flood with the whole region — Ganzirri, Nicotera, Limbadi, Torre di Faro. Get the IDs from
the response's own `facets[0].facets`, each carrying a ready-made `params` string.

---

## 10 September 2026 — Scilla opened

**FamilySearch does not hold Scilla** (four place-matched searches, zero records; its Calabrian full
text is Catanzaro/Vibo Valentia). **Antenati does**: Archivio di Stato di Reggio Calabria, **57
volumes**, births from **1850**. Scilla *marriages* on Antenati run **1905–1913 only**.

### The Bourbon index names the parents

The pre-unification *Stato civile della restaurazione* annual index at Scilla is laid out far better
than the Italian one that replaced it:

> **N. d'ord · Cognomi e Nomi dei nati · Patria · Professione · NOMI E COGNOMI DEI GENITORI ·
> giorno della nascita**

**A whole year's households of one surname can be read off a single opening, with parentage, without
opening any act.** That makes a Scilla surname sweep dramatically cheaper than the Sicilian one —
and it is the single most useful thing learned about these registers today.

### First read: Scilla, Nati 1861 (`an_ua2002933`, 134 images)

| Act | Child | Father | Mother |
|---|---|---|---|
| **228** | **Arena Rocco** | **Giuseppe Arena** | **Grazia Zirilli** |
| 209 | Arena Domenica | Santo Arena | Gioffrè (forename unclear) |

**A candidate, not a join.** The tree gives Rocco Arena b.1861 as the son of **Orazio** Arena and
**Giovana Zirilli**. The index gives **Giuseppe** and **Grazia Zirilli**. The mother's surname —
**Zirilli**, not a common name — matches; both forenames do not. Either the tree has the forenames
wrong, which it has done repeatedly today, or this is a different Rocco Arena. **Read the act itself
before joining.** After the Venerio episode this archive does not merge on a partial match.

### Rate limiting

Antenati now trips at roughly **three page loads**, and takes 15–20 minutes to clear — noticeably
tighter than earlier in the day, which suggests a cumulative daily budget rather than a burst limit.
Images remain unlimited. Plan the whole sweep before starting it: **one page load per volume**, and
do everything else from `tools/manifest.py` and `tools/index_sheet.py` offline.

There is no ark→container resolver: `dam-antenati/.../resolve`, `/ark/`, and `?ark=` all 404, and the
WordPress JSON is behind the same block. The container id has to come from the record page's live DOM.

---

## 10 September 2026 — Scilla act 228, and the index that lied

### The act

**Scilla, Nati 1861, atto 228** (`an_ua2002933`, image 117), declared 23 December 1861:

> …Comune di **Scilla**, Distretto di **Reggio**, Provincia della Prima Calabria Ulteriore, è comparso
> **Francesco Antonio Arena**, **figli di Filippo**, di anni **quarantadue**, di professione
> **marinaro**, domiciliato in Scilla… è nat[o] da **Serafina Arlotta**, di anni **ventotto**…
> nel giorno **venti** del mese di Dicembre… il nome di **Rocco**.
> Witnesses: Giuseppe Idone, 64; Francesco Antonio Polì, 70, proprietario. Parish note: baptised 23rd.

**Three generations**: **Filippo Arena** → **Francesco Antonio Arena** (b. c. 1819, *marinaro*) →
**Rocco Arena** (b. 20 Dec 1861). Sailors, like the Prostamo of Briatico — both coastal families the
tree records as neither.

### THE CORRECTION: the index's parents column was misaligned

Earlier today this archive read the 1861 index as giving Rocco Arena's parents as
**«Giuseppe e Zirilli Grazia»**, and noted that the rare surname *Zirilli* agreed with the tree's
*Giovana Zirilli* while both forenames did not. **It was filed as a candidate, not a join**, with the
words *"read the act itself before joining"*.

**The act says Francesco Antonio Arena and Serafina Arlotta.** The parents column had slipped by one
row: the Scilla index is a wide ruled table photographed across a gutter, and once the columns are
cropped apart with `index_sheet.py`, **the row a name sits on is not reliably the row its parents sit
on**.

**Never read parentage off a cropped index column. Use the index to get the act number, then read the
act.** The parents column is a finding aid, not evidence.

That caution is the only reason the archive does not now carry a wrong set of great-great-grandparents
— and it is the same mistake as the *Venerio* reading earlier the same day, caught this time because
the entry was flagged instead of merged.

### An unresolved conflict

| | |
|---|---|
| **Tree** | Rocco Arena b. 1861, son of **Orazio Arena** and **Giovana Zirilli** — no source |
| **Register** | Rocco Arena b. **20 December 1861**, son of **Francesco Antonio Arena**, marinaro, and **Serafina Arlotta** — atto 228 |

The 1861 register holds **exactly one Rocco Arena** and **neither parent matches**. Either the tree's
parents are wrong or its birth year is. Given the tree has already proved six years out on Salvatore
Mazza and six on Orazio Mazza, **the year is the likelier error** — but that is a hypothesis, and the
Arena line stays where it is until a record settles it.

### Method: Scilla scans are low resolution

Native size is **1934 × 1410** for a full opening — roughly half the Sicilian scans, and the IIIF
server refuses any request above 100%: *"Requests for scales in excess of 100% are not allowed."*
Ask for `/full/` on a `pct:` region rather than naming a width, and check `info.json` before
requesting a size. Two acts per image; act = 210 + 2 × (image − 108) in the 1861 volume.

---

## 10 September 2026 — Scilla, act 206: the Polistena documented, and a trade

### Scilla, Nati 1883, atto 206 (`an_ua16601246`, image 73)

> L'anno milleottocento ottant**atre**, addì **diciassette** di **Settembre**, a ore antimeridiane
> nove… Avanti di me **Minasi Raffaele, Assessore, pel Sindaco assente**, Uffiziale dello Stato Civile
> del Comune di **Scilla**, è comparso **Camillo Antonio Polistena**, di anni **quarantotto**,
> **pescatore**, domiciliato in questo Comune… alle ore pomeridiane nove e minuti trenta, del dì
> **sedici** del corrente mese, nella casa posta in **Via Grotte** al numero **quarantasette**, da
> **Giovanna Romano** sua moglie, **filatrice**, seco lui convivente… è nato un bambino di sesso
> maschile… a cui dà il nome di **Giovanni**.

**Giovanni Polistena — Angela Polistena's father — born 16 September 1883, Via Grotte 47, Scilla**,
that is, in **Chianalea**, the lane of houses standing in the water.

| | Tree | Register |
|---|---|---|
| Father | Antonio Polistena | **Camillo Antonio Polistena**, 48 → b. c. **1835**, *pescatore* ✓ agrees |
| Mother | Giovanna **Pontillo** | **Giovanna Romano**, *filatrice* ✗ **conflicts** |

The tree also gives its Giovanna Pontillo two parents **both surnamed Pontillo**, which reads like an
error in the tree rather than a second marriage. **Giovanna Romano** is the documented mother.

### The finding that runs across all of it: they were sea families

| Where | Who | Trade |
|---|---|---|
| Scilla, 1861 | **Francesco Antonio Arena** | *marinaro* — sailor |
| Scilla, 1883 | **Camillo Antonio Polistena** | *pescatore* — fisherman |
| Briatico, 1886 | **Alfonso Prostamo** and his father **Domenico** | *marinari* — sailors |

**Two provinces, three families, one trade — and the family tree records none of them as anything.**
The Sicilian Mazza, up on the mountain, are *braccianti* and *contadini* to a man. Until today this
archive could not say what a single one of these people did for a living.

### The Scilla index format, again

The post-1866 Scilla index is **«Casato e Nome» + «di [father's forename]»** — *"Polistena Giovanni
di Camillo Ant.°"*. That half-parentage sits on the same line as the name and is reliable, unlike the
Bourbon-era index's separate parents column, which is not. Use it to confirm you have the right
person before pulling the act.

Three acts per image in this volume: act = 202 + 3 × (image − 72).

---

## 10 September 2026, evening — the Scilla sweep pays off

### Scilla, Nati 1892, atto 230 (`an_ua16601257`, container `5Yb6no7`, image 79)

The single most useful act this archive has read at Scilla.

> L'anno mille-ottocento-novant**adue**, addì **nove** di **Ottobre**, a ore ante meridiane **dieci**
> e minuti **quindici**… Avanti di me **Minasi Luigi, assessore funzionante da Sindaco**… Comune di
> **Scilla** è comparso **Giovanni Arena**, di anni **trentatré**, **pescatore**, domiciliato in
> Scilla, il quale mi ha dichiarato che alle ore ante meridiane **undici** e minuti **trenta** del dì
> **sei** del corrente mese, nella casa posta in **Via Grotte** al numero **settantacinque**, da
> **Concetta Russo** sua moglie, **filatrice**, seco lui convivente… è nato un bambino di sesso
> maschile… a cui dà il nome di **Giuseppe**. Testimoni: **Perina**…

**Confirms** Giuseppe Arena b. 1892 (now with a day: **6 October**) and his mother **Concetta Russo**.
**Corrects** his father: Giovanni Arena is **33** in October 1892, so born about **1859**, where the
tree says 1870 — eleven years out. **Adds** Giovanni's trade (**pescatore**) and the address,
**Via Grotte 75** — the same lane where Giovanni Polistena was born in 1883 at number 47.

### Scilla, Nati 1870, atto 81 (`an_ua16601232`, container `wWqVnPB`, image 19)

Read *before* act 230, as the obvious way to reach Giovanni Arena. The 1870 index gave three Arena
births — Camillo di Antonio (53), **Domenico-Giovanni-Camillo di Giuseppe (81)**, Antonino di
Giuseppe (257) — and only one carried the name Giovanni.

> …è comparso **Giuseppe Arena di Domenico**, di anni **trenta**, **cordaio**, domiciliato e
> residente in Scilla… dalla di lui moglie **Serafina Vita di Giovanni**, di anni **venti**, donna di
> casa… in questo Comune, **Centro Acquagrande**, al quale figlio dichiara dare i nomi di
> **Domenico-Giovanni-Camillo**. Testimoni: Giuseppe Idone fu Rocco, 72; Candeloro Ciccone di
> Domenico, 30, servienti. *La parola interlineata Domenico deve leggersi Giuseppe.*
>
> ANNOTAZIONE: *…Arena Domenico… nel dì **trenta novembre milleottocentonovantanove**, nel Comune di
> Scilla, contrasse matrimonio con **Arena Maria**, ivi nata nel **1869**, N.° 166, e N.° 62 Registro
> dei matrimonii. — Reggio Cal. 23 Gennajo 1900.*

**It is the wrong man.** The margin calls him **Arena Domenico** and marries him to **Arena Maria**,
not Concetta Russo; naming custom agrees (Domenico = father's father, Giovanni only mother's father);
and act 230 then settles it by making the tree's Giovanni eleven years older. **It was tempting** —
the tree's Giovanni named his first son Giuseppe, exactly as custom predicts if his father were a
Giuseppe — which is precisely why it was held as a candidate and not merged.

Three Arena generations regardless: **Domenico → Giuseppe (b. c.1840, *cordaio*) →
Domenico-Giovanni-Camillo (b. 24 April 1870, Centro Acquagrande)**.

**The mother's surname is VITA, not Sita.** Confirmed independently by the 1913 marriage index, which
carries three Vita entries (acts 27, 10, 15) and no Sita at all. *Method note: when a surname read
from a single act looks doubtful, the same comune's index for another year is a free second opinion.*

### Scilla, Matrimoni 1913 — the entire index transcribed (`an_ua16594965`, container `5K7arD3`)

Antenati's Scilla marriages run **1905–1913 only**. The images are **not rate-limited** (only the
HTML is), so all eleven index openings, images 75–85, came down for nothing. **58 marriages,
77 surnames**, in `data/scilla-matr-1913.tsv`.

**The negatives are the finding: no Arena, no Donato, no Polistena, no Mazza married at Scilla in
1913.** The Polistena × Donato marriage this archive wanted — four of Angela Polistena's grandparents
in one act — is either outside 1905–13 or was not celebrated at Scilla. Eight volumes left in the
window.

Commonest surnames: Bueti 6, Catalano 4, Oliveri 4, Bellantoni 3, Cambareri 3, Infantino 3,
Ciccone 3, Scarfone 3.

**One index entry read as a possible *Mazza* bride** (no. 32) — which would have put the Sicilian
surname in Calabria. The act itself (atto 31, 20 September 1913) says **Muzzi**: Majori Carmelo, 27,
*falegname*, born Gallico, of Vincenzo and Morelli Caterina, married **Muzzi Santa Maria**, 24,
*casalinga*, of Scilla, daughter of Carmelo and Marino Maria. **Read the act, not the index** —
the third time that rule has earned its keep here.

### Method: how to get an Antenati ark without guessing

The volume page carries a link `search-registry/?tipologia=Nati&serie=<id>` that lists **every**
volume in the series with its ark. Scilla, Stato civile italiano, Nati = **serie 16594786**, 39
volumes. The listing's year facet gives the doubled years — **1866 (2), 1875 (2), 1884 (2),
1885 (2)** — so the ark is computable exactly:

    ark(Y) = an_ua16601229 + (Y - 1867) + (doubled years in [1867, Y-1])

Checked against two known volumes: 1883 → 1246 ✓, 1870 → 1232 ✓. Predicted 1892 → **1257**, and the
page confirmed *Registro: 1892*. **Two page loads for the whole series instead of one per year.**

### Scilla, Nati 1851 (`an_ua2002901`, container `LeJQDD6`, 131 images, index at 123–131)

The Bourbon-era *Tavola annuale alfabetica de' Nati* — the index that names both parents.
**No Donato in it.** The D block runs entries **65–75**: seven Di Franco, two Dormì, one De Marco,
one De Alessandro. Entry 64 is the last C, entry 76 begins the F, so the block is complete.

**Michele Donato is not born at Scilla in 1851.** His eldest son was born 1878, so his birth sits
somewhere around 1848–1858. Given the tree has now been six years out twice and **eleven years out
on Giovanni Arena**, the year is the likelier error.

The A section of the same index holds **one** Arena birth — Arena Maria, of Pasquale. The Scilla
Arena were not a numerous family in the 1850s.

**Technical note: these scans are small.** About **1034 × 1473** and **1991 × 1480**, against
4659 × 3741 for the Italian-era volumes. The IIIF request must ask for `/full/` (or `pct:` +
`/full/`), never a width — a width larger than native returns **403 Forbidden**. Check `info.json`
first. This low resolution is also why the 1861 index's parents column misled this archive earlier.

### The queue this leaves

1. **Scilla, Nati ~1859 — Giovanni Arena.** The best lead in the archive: the Bourbon index names
   parents, so one opening gives his father and mother outright. The restaurazione arks are **not**
   computable — that series interleaves Nati, Morti and Matrimoni, so consecutive Nati years jump by
   2–4 — meaning one portal page load per year.
2. **Scilla, Nati 1845–1860 — a Donato.** Same index, same method.
3. **Scilla, Matrimoni 1899, atto 62** — Arena Domenico × Arena Maria, named in act 81's margin.
4. **Scilla, Matrimoni 1905–1912** — eight volumes; Polistena × Donato is not in 1913.

### Scilla, Nati 1859, atto 46 (`an_ua2002928`, container `5vEYzey`, image 156)

Opened looking for **Giovanni Arena**, whom act 230 of 1892 had just relocated from 1870 to about
1859. **He is not there.** The A section holds exactly three Arena births:

| act | child | parents | date |
|---|---|---|---|
| 46 | Arena **Domenico** | **Orazio e Zirilli Giovanna** | 10 February |
| 111 | Arena Maria | Giosafatto e Longordo Rosaria | 1 May |
| 205 | Arena Annunziato | Santo e Gioffrè Giovanna | 15 September |

**Act 46 is worth more than the act that was wanted.** Orazio Arena and Giovanna Zirilli are the
couple the tree names as Rocco Arena's parents, and until now the archive had found **neither of
them in any register**. The 1861 act said Francesco Antonio Arena and Serafina Arlotta, and the
honest reading for a day was that the tree might have invented them. **It did not.** They were at
Scilla and having children.

This does **not** make Rocco their son — 1861 holds exactly one Rocco Arena and he is Francesco
Antonio's. What it does is move the likely error from the *parents* to the *year*, which is now a
bounded, findable thing.

*(Note: the 1892 birth index carries an Arena Giovanna **di Annunziato** at act 222 — probably this
act-205 boy's daughter, thirty-three years on.)*

### A tree duplicate, flagged and deliberately not merged

The export gives Orazio Arena **two wives**: `@I374@` Giovanna Zirilli b. 1827, mother of Guiseppe;
`@I455@` Giovana Zirilli, undated, mother of Rocco. Same husband record. That is the classic
signature of an accidental duplicate, and act 46 shows a single couple.

**Not merged.** Surname endogamy at Scilla is an observed fact, not a theory: the 1913 marriage index
alone has **Bueti × Bueti, Cambareri × Cambareri, Larizza × Larizza and Vizzari × Vizzari**. A second
wife of the same surname is exactly the sort of thing that happens here. The test is Rocco Arena's
actual birth act, which will name his mother.

### Method: getting every ark in a series in ONE page load

The `search-registry` listing has a hidden page-size control, `#search_size`, with a **100** option.
Setting it and dispatching a `change` event navigates to the same URL plus **`&s_size=100`** — so a
55-volume series comes back on one page instead of six.

    https://antenati.cultura.gov.it/search-registry/?tipologia=Nati&serie=<id>&s_size=100

Scilla series ids: **Stato civile italiano, Nati = 16594786** (39 vols, 1866–1904);
**Stato civile della restaurazione, Nati = 2002440** (55 vols, 1816–1865).
All 55 restaurazione arks are now in **`data/scilla-arks.tsv`** — they are *not* computable from the
year, because that series interleaves Nati, Morti and Matrimoni and the gaps run 2–4.

**This is the single most useful Antenati technique this archive has found**, given that the portal
rate-limits at roughly three page loads: it turns "one load per year" into "one load per series".

---

## 13 September 2026 — the children's acts

A method that should have been obvious three days ago: **when a man cannot be found, read his
children's birth acts.** An Italian birth act names the declaring father *with an age*. Two men who
had resisted a direct search fell out of volumes that were already open.

### Scilla, Nati 1892, atto 162 — Annunziata Donato (`an_ua16601257`, container `5Yb6no7`, image 56)

Cost **zero** extra portal page loads: the 1892 volume was already in hand for act 230.

> …è comparso **Michele Donato**, di anni **trentasei**, **pescatore**, domiciliato in **Scilla**…
> alle ore pomeridiane **quattro** e minuti **trenta** del dì **sei** del corrente mese, nella casa
> posta in **Via Grotte** al numero **trentuno**, da **Maria Sofi** sua moglie, **filatrice**, seco
> lui convivente… a cui dà i nomi di **Annunziata**. Testimoni: **Arlotta Giuseppe**, 56, pescatore;
> **Ponte Antonio**, 38, pescatore.

- **Michele Donato is 36 in July 1892 → born about 1856, not 1851.** That is exactly why the 1851
  index had no Donato in it. Five years out, the same shape of error as everywhere else in this tree.
- **Maria Sofi confirmed** as the tree has her.
- **Trade: pescatore** — the tree records none.
- The marginal annotation gives a death **the tree does not have at all**: Annunziata Donato
  **died at Scilla on 26 August 1975**, death act 30 of that year, aged 83. Her daughters Angela and
  Giovanna Polistena are in the Nudgee register in Brisbane. **Their mother never left.**
- Witness **Arlotta** is the surname of Rocco Arena's mother in act 228 of 1861 — thirty-one years
  and two families apart, on the same few hundred metres of shore.

### Scilla, Nati 1893, atto 22 — Anna Arena (`an_ua16601258`, container `w9WVxa9`, image 9)

The ark was **computed** from the series rule, not looked up; the title page confirmed *Registro: 1893*.

> …è comparsa **Giovanna Zumbo**, di anni **sessanta**, **levatrice**… nella casa posta in **Via
> Acquagrande** al numero **quarantuno**, da **Costa Generosa**, **filatrice**, moglie di **Arena
> Rocco**, **marinaro**, ambedue domiciliati in Scilla… a cui dà il nome di **Anna**.

**The trick fails here, and the first line says why**: the declarant is the **midwife**, not the
father, and a midwife's declaration carries no parental ages. Rocco Arena's birth year is still open.

What it does give:
- Anna Arena's date **17 January 1893** and her mother **Generosa Costa** — both exactly as the tree.
- Rocco Arena's trade: **marinaro**.

**That last point cuts against the archive's own hypothesis and is recorded as such.** The Rocco
Arena of act 228 of 1861 is the son of **Francesco Antonio Arena, also a marinaro**, and trades
passed father to son. Weak evidence — but it points *away* from "tree's parents right, year wrong"
and *toward* "tree's year right, parents wrong". Both can be true at once: Orazio Arena and Giovanna
Zirilli are certainly real (act 46 of 1859) **and** Rocco may simply not be their son.

### Two Arena households, two quarters

| street | man | trade | year |
|---|---|---|---|
| **Via Grotte 75** | Giovanni Arena | *pescatore* | 1892 |
| **Via Acquagrande 41** | Rocco Arena | *marinaro* | 1893 |
| **Centro Acquagrande** | Giuseppe Arena | *cordaio* | 1870 |

Giuseppe Arena of Via Grotte and Anna Arena of Via Acquagrande married each other. Both are
great-grandparents in this archive.

And **Via Grotte** now carries three of the four Calabrian quarters: Polistena at no. 47 (1883),
Donato at no. 31 (1892), Arena at no. 75 (1892). They were neighbours in Chianalea.

### A correction to a correction

The previous entry said act 230 "confirmed the year and gave the day" for Giuseppe Arena. That was
too generous. **The tree says 10 June 1892; the register says 6 October 1892** — the year agrees and
the date does not. The 1892 index holds only one Arena Giuseppe and his mother is Concetta Russo, so
it is certainly the same child. Corrected on the page and on his person page.

### Scilla, Nati 1856 — the year the Tavola is a separate volume

1856 has **two** arks, and they are not two halves of the year: `an_ua2002917` (container `wR8JBDp`,
107 images) holds the **acts**, running to act 200 on 8 November with **no index at all**;
`an_ua2002920` (container `04rZDNY`, **34 images**) is the **Tavola annuale**, at images 26–32.
Worth knowing before spending a page load looking for an index that is not there.

**A section, complete (nine entries):** Arena Francesca (28, *Giosafatto e Longordo Rosaria* — the
same couple as act 111 of 1859), Arlotta Maria Concetta (75), Arlotta Rocco (83), Arbitrio Domenico
(128), Arbitrio Francesco (141), Amendola Francesco (158), **Arena Domenico (180, *Orazio e Zirilli
Giovanna*, 3 September)**, Arbitrio Domenico (175), Alfonzetti Concetta (238).

- **Orazio Arena and Giovanna Zirilli have a SECOND son Domenico**, three years before act 46 of
  1859. The first almost certainly died in infancy and the name was reused — ordinary practice, and
  further confirmation that this couple was real and reproducing at Scilla through the 1850s.
- **No Rocco Arena of any parentage in 1856**, and none in 1859. Orazio's Rocco is in neither.

### The Donato are not at Scilla in the 1850s

Three complete D blocks, each bounded by the last C above and the first F below:

| year | D entries | Donato? |
|---|---|---|
| 1851 | 65–75 — seven Di Franco, two Dormì, De Marco, De Alessandro | **none** |
| 1856 | 24–235 — Denisi, six Difranco, two Dormì, D'Elia, De Nava, De Marco | **none** |
| 1859 | 73–275 — six De Franco, two Dormì, De Ciccio, De Elia, D'Ignoto | **none** |

Meanwhile the **1892** index has *two* Donato households: **Donato Annunziata di Michele** (162) and
**Donato Domenico di Rocco** (38).

**The question has changed shape.** Not *"which year was Michele Donato born at Scilla?"* but
**"when did the Donato come to Scilla, and from where?"** On this evidence the surname arrives
between 1859 and 1892, and Michele was probably born in another comune. His sailing from **Palermo**
in 1908 is at least consistent with a mobile family.

Three sampled years is not a proof — 1852–55, 1857, 1858 and 1860–65 are unread. But the next move is
his **marriage**, not his birth: a marriage act names the groom's *comune of birth* outright. His
eldest son was born 1878, so the marriage is about 1875–77 — **outside** Antenati's Scilla marriage
series, which begins at 1905. That means the Reggio Calabria *processetti* or another comune.

---

## 13 September 2026, second run — America, and the NAA comes back up

### The Ellis Island and New Orleans index

Free, no account needed for the index, and it covers **New Orleans as well as Ellis Island**. The
insight is blunt: **an arrival manifest records an age**, and an age is a birth year, and birth years
are what this tree keeps getting wrong. Endpoint reverse-engineered from the site's own Quick View:
`POST /wp-admin/admin-ajax.php` with `action=passenger_quick_view&passenger_id=<id>&nonce=<n>`,
which returns line number, film, frame and a **FamilySearch image ark**.

| who | arrived | age | → born | ship | note |
|---|---|---|---|---|---|
| **Rocco Arena** | Ellis Is., 21 Mar 1900 | **39** | **1861** | *Trave* ex Genoa | married, **US citizen** |
| **Michele Donato** | **New Orleans**, 1908 | **52** | **1856** | *Liguria* | T905/19/763 |
| **Anna Arena** | Ellis Is., 23 May 1899 | **6** | 1893 | *Archimede* ex Naples | line 4 |
| Giavanni Arena | Ellis Is., 23 May 1899 | 45 | 1854 | *Archimede* | **line 3 — with Anna** |

**ROCCO ARENA RESOLVES THE THREE-DAY CONTRADICTION, AGAINST THE DIRECTION THE ARCHIVE WAS LEANING.**
Three strands now agree: 1861 holds exactly one Rocco Arena and he is Francesco Antonio's; Rocco is a
*marinaro* in 1893 and Francesco Antonio a *marinaro* in 1861; and an American clerk who never saw
this tree wrote down an age that gives 1861. **The tree's year is right; its parents are wrong.**
Caveat recorded on the page: manifest ages are approximate and a man born 20 December 1861 would be
38, not 39, in March 1900. It does not pin the date — it rules out a birth years away from 1861.

**MICHELE DONATO: second independent witness to 1856.** And the "Donato arrived at Scilla late"
hypothesis is **dead** — fifteen Donato gave Scilla as their last residence at Ellis Island between
1893 and 1921. They were a Scilla family. Where *he* was born is still open.

**ANNA ARENA crossed in 1899, not 1894**, aged six not one — and on the line immediately above hers,
same film and frame, is Giavanni Arena, 45, of Scilla. She travelled with him. Her father had
arrived earlier and was already naturalised; her brother Antonio was born in New York in 1895.

**The families were already travelling together.** On the *Sicilian Prince*, 12 August 1903:
line 1 **Annunziata Polistena, 17**, line 2 **Giovanni Donato, 16**, both of Scilla — thirteen years
before a Polistena married a Donato. Lines 28–29, Giuseppe and Maria Polistena, a married couple.
And on the *Neustria*, 13 March 1901, Pasquale Donato and Lorenjo Costa are two lines apart.

### NAA RecordSearch is back

It returned "session expired" for a whole day on 10 September. On 13 September it works normally.

- **DOMENICA PROSTAMO — best candidate found.** Not under Prostamo; the only Domenica *Mazza* in the
  index arrived 1968. But **MAZZA Domenico, 1 March 1951, UGOLINO VIVALDI ex GENOA, item 30133197**
  is the right month, year, embarkation port and *married* surname, one letter out on the given name
  — an ordinary slip off a handwritten manifest. The only Mazza on the voyage. **Candidate, not a
  documented identification.**
- **A living child of Domenica** placed on the same voyage (details withheld under the living-people
  standard). Infants are routinely not indexed.
- **FRANCESCA PROSTAMO — the open question answered.** She was flagged as "on the *Roma* with
  Francessco and not in the family tree". **She is in the tree**: his daughter, born 1945 at
  Briatico, aged twelve. What was missing was her crossing, not her.
- **ANGELA POLISTENA** is not indexed, but her **brother Antonino** is, on the **SURRIENTO arriving
  17 June 1949** — the exact date the tree gives for her. Same day, same ship. The same item also
  carries an **ARENA Antonina**, which is worth a note: Angela would marry an Arena.
- **MICHAEL ANTONIO POLISTENA** (28 May 1950, Fremantle): **not in the index** under Polistena.

### Scilla, Nati 1875 — Giuseppi Polistena is not there

1875 is a third doubled year where the two arks are not two halves: `an_ua16601237` (container
`5K7aGNQ`, 57 images) is Parte I + Parte II with no index; `an_ua16601238` (container `w9WVGVa`,
37 images) carries the **Indice annuale at images 34–37**.

The complete P section holds **exactly two Polistena**: *Polistena Vittoria di Francesco* (119) and
*Polistina Giovanni di Salvatore* (235). **Neither is Camillo Antonio's, and there is no Giuseppe.**
The Ellis Island manifest makes Giuseppe Polistena thirty in August 1903, so **about 1873** — the
next volume is `an_ua16601235`.

The same P section carries **Pontillo Annunziato di Domenico**, which at least confirms *Pontillo* as
a genuine Scilla surname — so the tree's "Giovanna Pontillo" is a plausible name even though act 206
of 1883 says the mother was Giovanna **Romano**.

### Scilla, Nati 1858 — a second Rocco Arena, and a correction to this morning's conclusion

`an_ua2002925`, container `wQYJdjz`, 124 images, Tavola at images 119–124.

The 1858 A section holds eleven entries and **exactly one Arena** — and it is a **Rocco**:

> **60 · Arena Rocco · Scilla · Santo e Gioffrè Giovanna · 23 Aprile**

The same couple appear again at act 205 of 1859 with a son Annunziato.

**This qualifies what was published this morning.** The crossings page said three strands agreed
that the Ellis Island manifest confirmed act 228 of 1861. The literal claim — *1861 holds exactly one
Rocco Arena* — is still true. The useful claim — *there is only one Rocco Arena of about the right
age to choose from* — **is not true any more.**

The arithmetic still favours 1861:

| candidate | born | age in March 1900 | manifest says |
|---|---|---|---|
| act 228 of 1861 | 20 Dec 1861 | **38** | 39 |
| act 60 of 1858 | 23 Apr 1858 | **41** | 39 |

Thirty-eight is nearer than forty-one, and the tree independently says 1861. But "three strands
agree" was a cleaner sentence yesterday than it is today, and the note has been added to the page
rather than left out of it.

**No Giovanni Arena in 1858 either.** He is in neither of the two years his son's act points to.
1857 (`an_ua2002922`) and 1860 (`an_ua2002931`) remain.

### Scilla, Nati 1860 — the Arena question answered, by a sibling pair

`an_ua2002931`, container `wr9rbv8`, 142 images, Tavola at images 136–142. The A section holds ten
entries and three Arena births:

| act | child | parents | date |
|---|---|---|---|
| 43 | Arena Domenico | **Giovanni e Longordo Maddalena** | 2 March |
| 45 | **Arena Giuseppe** | **Franc. Ant.o e Arlotta Serafina** | 5 March |
| 161 | Arena Maria Annunziata | **Orazio e Zirilli M.a Giovanna** | 27 August |

**Act 45 ends four days of argument, and not by arithmetic.**

- **The tree** gives Orazio Arena exactly **two** children: **Rocco** and **Guiseppe**.
- **The register** gives **Francesco Antonio Arena and Serafina Arlotta** a **Giuseppe** on
  5 March 1860 and a **Rocco** on 20 December 1861 — twenty-one months apart.
- **Orazio Arena and Giovanna Zirilli**, now documented across **four** years (1856, 1858, 1859,
  1860), have **Domenico, Domenico and Maria Annunziata** — and never a Rocco or a Giuseppe.

It is the same sibling pair, in the same order, hung on the wrong father. The tree took Francesco
Antonio's household and attached it to Orazio. That also makes the 1858 Rocco (Santo's son) and the
manifest-age arithmetic beside the point: the identification no longer rests on an age at all.

**What this opens.** Act 228 calls Francesco Antonio Arena *figlio di Filippo* — so **Filippo Arena**
is a documented generation the tree does not have. And a lead, labelled as one: Orazio's first son is
**Domenico**, twice, which on naming custom makes **Orazio's own father a Domenico Arena**.

Also recorded so they are never merged: the **Giovanni Arena of act 43**, fathering a child in 1860,
is an adult born in the 1830s and **not** the Giovanni Arena this archive wants.

**Giovanni Arena is now absent from 1858, 1859 and 1860** — all three years his son's act allows.
1857 (`an_ua2002922`) remains; after that the likeliest explanation is another comune.

### Scilla, Nati 1857 — and the Giovanni Arena search closes

`an_ua2002922`, container `Lpp8OGq`, 138 images, Tavola at images 131–138. The A section holds eight
entries, two of them Arena:

| act | child | parents | date |
|---|---|---|---|
| 68 | Arena Clemente | Antonio e Adaloro Giuseppa | 16 March |
| 100 | Arena Filippo | **Giovanni e Longordo Maddalena** | 9 May |

**No Giovanni Arena born.** That makes **four consecutive years read in full — 1857, 1858, 1859,
1860 — all negative.** Act 230 puts his birth between October 1858 and October 1859; the archive has
now read two years either side of that window.

**Giovanni Arena was very probably not born at Scilla.** The search is closed rather than continued.

What those years *do* contain is a **Giovanni Arena who is a father** — married to Maddalena
Longordo, with Filippo in 1857 and Domenico in 1860. An adult born in the 1830s, recorded here so
nobody merges him with the man we want.

Next move: his **marriage to Concetta Russo** (about 1890), which names the groom's comune of birth.
Antenati's Scilla marriages run 1905–1913 only, so that means the Reggio Calabria *processetti*.

---

## 13 September 2026, third run — the Arena line goes back two more generations

### Scilla, Nati 1819, atto 186 — Filippo Arena and Domenica Costa

`an_ua2002808`, container `58rKlpd`, 121 images, **Tavola at images 115–121**. The 1819 index is
headed *"TAVOLA annuale alfabetica de' nati in questo Comune di Scilla nell'anno 1819"* and has a
five-entry A section. The fifth:

> **5 · Arena Francesco · Filippo e Dom.<sup>ca</sup> Costa · 25 9<sup>bre</sup> · 186**

Act 228 of 1861 makes Francesco Antonio Arena **42** on 23 December 1861 and calls him
*figlio di Filippo*. A birth on **25 November 1819** makes him forty-two years and one month.
**Exact.**

The direct line of the two children now runs:

**Filippo Arena × Domenica Costa** → **Francesco Antonio Arena** (b. 25 Nov 1819, *marinaro*) ×
**Serafina Arlotta** → **Rocco Arena** (b. 20 Dec 1861, *marinaro*) × Generosa Costa →
**Anna Arena** (b. 1893) → Rocco Arena (b. 1924) → Nancy Arena → the two children.

**Four of those people are not in the export at all.** Recorded in `data/documented-additions.tsv`
and on `/corrections`, because the charts draw the tree as given and these cannot go on them.

Worth a note and no more: Francesco Antonio's mother is a **Costa**, and three generations later his
grandson married **Generosa Costa**. On present evidence a coincidence of a common Scilla surname.

### The marriage is not at Scilla

All **54** Scilla *restaurazione* **Matrimoni** arks, 1816–1865, fetched in **one page load** with
`s_size=100` and added to `data/scilla-arks.tsv` (the file now carries a `tipologia` column and 109
arks). Series id for Scilla under the restaurazione fondo is **2002440**; `tipologia=Matrimoni`
filters it.

The marriage Tavola is the most efficient document in the system: **two rows per marriage, groom
above bride, with a parents column for each** — four parents per opening.

- **Matrimoni 1859** (`an_ua2002639`, container `LzjPNeG`, Tavola at 77–80): A section has **one**
  entry, a Messinese groom. No Arena.
- **Matrimoni 1858** (`an_ua2002637`, container `wQYJq7q`, Tavola at 73–76): A section has **one**
  entry. No Arena.

Giuseppe was born 5 March 1860 and the birth indexes for 1856–1859 show the couple with **no
children before him**, so the marriage should sit in 1858 or early 1859. It is in neither.

**The likeliest explanation is an assumption, not a gap.** An Italian marriage is registered where it
is *celebrated*, usually the **bride's** parish. If Serafina Arlotta was not of Scilla, the act is in
her comune — and that would also explain why her birth has not turned up. Two specific, findable
things instead of open ground.

### Scilla, Nati 1833 and 1821 — a retraction

**1833** (`an_ua2002847`, container `5B6RQPk`, Tavola at 94–100). A section, six entries:

> **1 · Arena Orazio · Bonaventura e Romano Marianna · 4 Febraro 1833**

**No Serafina Arlotta** — two Arlotta births in the year and both male (Gaetano di Pasquale;
Giuseppantonio di Giovanni e Costa Maria). Act 228 makes her 28, so 1833 is the year her age points
to. Together with the missing marriage in 1858 and 1859, that supports the reading that
**Serafina Arlotta was not of Scilla**: her marriage would be registered in her own comune, and so
would her birth.

**1821** (`an_ua2002812`, container `04rZVeY`, Tavola at 94–99). A section, ten entries, three Arena:

> **10 · Arena Orazio · Gius.<sup>e</sup> e M[igliara?] Teresa · 14 X<sup>bre</sup>**

**The tree dates Orazio Arena to 1821 and gives no source. Here is an Orazio Arena born 14 December
1821.** Much the better of the two candidates.

**And this retracts one of this archive's own inferences.** Earlier the same day it argued, labelled
as a lead, that because Orazio's first son is Domenico twice, naming custom made *his* father a
Domenico Arena. **Neither candidate's father is a Domenico** — 1821 gives Giuseppe, 1833 gives
Bonaventura.

**The failure is instructive and the custom is probably fine.** What was wrong was the assumption
underneath it: that the first child *this archive had found* was Orazio's *first* child. The Scilla
indexes for **1850–1855 are unread**. A son Giuseppe in one of them — named for a paternal
grandfather Giuseppe, exactly as act 10 of 1821 predicts — would restore the custom perfectly and
leave Domenico as the second son, named for Giovanna Zirilli's father.

**The rule:** naming custom is only as good as your knowledge of birth order, and a register read
from 1856 onward cannot give you the birth order of a couple who married before 1856. Never infer
from a partial sweep.

### The sibling sweep — Scilla, Nati 1852–1855

Run to find Rocco Arena's brothers once he had been reassigned to Francesco Antonio Arena. All four
years now read in full.

**Francesco Antonio Arena × Serafina Arlotta:**

| act | child | date |
|---|---|---|
| 1852 · 48 | **Arena FILIPPO** (*Ant.º e Arlotta Serafina*) | 14 February |
| 1853 · 2 | Arena Domenico (*Francesant.º e Serafina Arlotta*) | 24 March |
| 1860 · 45 | Arena Giuseppe | 5 March |
| 1861 · 228 | **Rocco Arena** | 20 December |

**THE FIRST SON IS FILIPPO, AND FILIPPO IS EXACTLY WHO HE SHOULD BE.** Act 186 of 1819 gives
Francesco Antonio's father as **Filippo Arena**; custom names the first son for his father's father.
This fell out of a sweep run for another purpose, which is the strongest kind of confirmation.

It also moves the marriage to **1851 or earlier** — the real reason they are absent from the 1858 and
1859 marriage indexes. The "married in the bride's comune" guess may still be true but is no longer
needed to explain anything.

*Caveat on act 48:* the 1852 index writes the father **"Ant.º"** where 1853 writes
**"Francesant.º"**, so the identification rests on the surname plus the wife's distinctive name.

**Orazio Arena × Giovanna Zirilli:** the same 1853 opening gives **Arena Teresa, 17 October** —
their earliest known child; 1852, 1854 and 1855 hold none. **This vindicates the retraction**: the
Domenico of 1856 was never the first child.

**And the Orazio question splits.** Custom gives the first *daughter* her paternal grandmother's
name, and act 10 of 1821 makes Orazio's mother a **Teresa** — support for the 1821 candidate. But
that same act makes his father a **Giuseppe**, and Orazio's first *son* is Domenico, with 1852–1855
now read and no earlier son to rescue it. **The two halves disagree.** Orazio Arena's own birth stays
a candidate.

**1854 also produced a man worth not confusing with another:** act 1, **Arena Giovanni, di Antonio e
Arlotta Rosa, b. 20 April 1854**. Not the Giovanni Arena of act 230 (b. c.1859) — but almost
certainly the **Giavanni Arena, 45, of Scilla** who escorted six-year-old Anna Arena on the
*Archimede* on 23 May 1899, where a birth on 20 April 1854 makes him exactly forty-five that day.

**1852 is a third doubled year of the same shape**: acts in `an_ua2002904`, Tavola bound alone in
`an_ua2002907` at images 33–40. Like 1856 and 1875.

---

## 13 September 2026, fourth run — the manifest images (item 6)

FamilySearch and FindMyPast logins restored. **Method for reading a FamilySearch image without the
viewer:** the page is DeepZoom. Fetch
`/service/records/storage/deepzoomcloud/dz/v1/<ark>/image_files/<level>/<col>_<row>.jpg`
in-page with `credentials:'include'`, stitch onto a canvas, replace the document body with it and
screenshot. Descriptor at `.../image.xml` gives Width/Height; max level = `ceil(log2(max(W,H)))`.
The Liguria page is 4048 × 4097, so level 13 is native.

### S.S. Liguria, Palermo → New Orleans, sailed 22 February 1908

`3:1:33S7-95CH-L8S` — NARA T905 roll 19, image 763.

| line | | age | | trade | residence | nearest relative in Italy | destination |
|---|---|---|---|---|---|---|---|
| **15** (no. 130) | **Donato, Michele** | 52 | married | **sailor** | Scilla, S. Calabria | **"Wife Maria Sofi, Via Grotte, Scilla"** | **Quincy, Florida** |
| **16** (no. 131) | **Polistena, Giovanni** | 24 | single | **sailor** | Scilla, S. Calabria | **"Father Antonino Polistena and mother Giovanna Romano, Scilla"** | **Quincy, Florida** |

**They are on consecutive lines.** Michele Donato and Giovanni Polistena crossed together, for the
same town in Florida — and about eight years later Giovanni married Michele's daughter Nunziata.

**ROMANO, NOT PONTILLO — SETTLED.** The tree gives Giovanni Polistena's mother as Giovanna
*Pontillo*. Act 206 of 1883 says Giovanna *Romano*. This archive carried that as an open conflict for
days, noting each time that Pontillo is a genuine Scilla surname and the tree might be right. **It is
not.** A US immigration manifest, taken from Giovanni's own statement twenty-five years after his
birth and half a world from Scilla, says **Giovanna Romano**. Two independent records, two
continents, one answer.

The father's name moves *towards* the tree: *Camillo Antonio* in the act, *Antonio* in the tree,
*Antonino* on the manifest — the same man, and the tree's version was never the problem.

**Michele Donato gets a third witness to 1856** (52 in 1908), a trade (**sailor**, consistent with
*pescatore* in 1892), and confirmation of **Via Grotte** — the street act 162 gives as no. 31 —
sixteen years and one ocean later. His wife **Maria Sofi** is confirmed by name.

**And Giovanni Polistena has a crossing the tree does not record at all.**

### The Archimede, 23 May 1899 — the manifest names the relationships

`3:1:3Q9M-C9TH-X9BL-2`, 5438 × 3911, list Z-25, lines 3 and 4.

> **3 · Arena Giovanni**, 45, married, **Sailor** — going to join: **"brother Rocco, N. York, Mulberry St"**
> **4 · "Niece, Anna Arena"**, 6, occupation **none**

**Line 4 does not begin with a surname. It begins with the word "Niece."** And line 3's
join-a-relative column says *brother Rocco*. So the document states, twice over and without any
inference from this archive:

- **Giovanni Arena is Rocco Arena's BROTHER** — a sibling the family tree does not have.
- **Anna Arena is Rocco's daughter**, brought over by her uncle at six.
- **Rocco Arena was living on MULBERRY STREET, New York**, in May 1899.

His age of 45 matches **Arena Giovanni, b. Scilla 20 April 1854** to the day. **One loose end:** that
act names the mother **Rosa** Arlotta where Rocco's names her **Serafina** Arlotta. The father in both
is written *"Ant.º"* — exactly how the 1852 act writes Francesco Antonio.

### The Trave, 21 March 1900 — and a bounded negative

`3:1:3Q9M-C9TH-F86F`, 4839 × 3923, page 117, line 27: **Arena Rocco**, 39, married, **Sailor**,
nationality **"Citizen U.S.A."**, last residence **Scilla**, carrying **$50**.

The trade confirms the *marinaro* of act 22 of 1893.

**Note for anyone repeating this: the 1900 form has no parental columns.** It cannot name Rocco's
father, and no amount of re-reading will make it. That question needs a different record — his
marriage, or a death record.

---

## 13 September 2026, fifth run — the marriage, and the American households

### Scilla, Matrimoni 1851 — the marriage is found, the bride's parents are not

`an_ua2002614`, container `LD6brxB`, Tavola at images 88–96. **Entry 1 of the A section is
"Arena Francesco" and "Arlotta Serafina", of Scilla.** So the marriage is **1851** — which fits their
first son Filippo being born 14 February 1852, and finally explains why 1858 and 1859 were empty.

**And then it stops being clean.** Entry 1's parents column carries **four** lines for two names —
*Filippo, e Costa Dom.ca* / *Diego, e Vita Anna* / *Cosimo e Costa Maria* / *Gius.e e Bellantoni
Teresa* — where every other entry on the page carries one per spouse. Either the block holds two
marriages under one ordinal, or the parents are written high in their cells. **This archive cannot
tell which line belongs to which name and is not guessing.** *Filippo e Costa Domenica* matches act
186 of 1819 exactly, which is suggestive and is not proof.

**A warning for whoever picks this up.** The tavola's number column gives 19 and 20 for that block.
Acts 19 and 20 of the *solenne promessa* register are **Bruno × Calario** and **Papalia × Briganti** —
both read, neither ours. So those numbers index something else, most likely the separate *atti di
matrimonio* series bound in the same volume. **Find that series before trusting any number from this
tavola.** This is the 1861 column-alignment trap in a new costume.

### United States Census, 1900 — Manhattan, Ward 6, ED 117, sheet 17A, line 16

`1:1:MSJ5-T7D`. **The richest single record this archive has found.**

> **Rocco Arena**, 39, head, b. **September 1861** Italy, **arrived 1892**, **married 10 years**
> **Genneroso Arena**, 30, wife · **Anna Arena**, 7, daughter · **Antonio Arena**, 5, son, **b. New York**
> also in the household: **Lorenzo Costa** 24 · **Rocco Arlotta** 23 · **Domenico Arena** 18 ·
> **John Arena** 42 · **Rafael Arena** 17

**Confirms four tree facts at once** — the 1892 arrival, Generosa Costa, Anna, and Antonio born in New
York. **Adds two:** they were **married in 1890**, and Rocco gave his birth as **September 1861**
against act 228's 20 December. Census months are self-reported; **the year agrees**, which is the part
that was ever in doubt.

**The lodgers are the finding.** A **Costa** (Generosa's surname), an **ARLOTTA** (Rocco's mother's
surname) and **three more Arena**. A piece of Scilla in one tenement. **John Arena, 42** is all but
certainly brother Giovanni; **Lorenzo Costa, 24** is all but certainly the *Lorenjo Costa, 26, of
Scilla* off the *Neustria* in March 1901.

### New York City Births — four children, three unknown to the tree

| child | born | in the tree? |
|---|---|---|
| Antonio Arena | **4 October 1896** | yes (as 1895) |
| **Sarafina Arena** | **14 August 1898** | **no** |
| **Clementina Arena** | **18 December 1900** | **no** |
| **Antonino Arena** | **12 October 1902** | **no** |

**Sarafina died on 30 January 1900** and was buried the next day, aged seventeen months — which is
why she is not in the census taken that June, and why nobody remembered her.

**Her name is evidence.** Act 228 gives Rocco's mother as **Serafina Arlotta**. In New York in 1898 he
named a daughter Serafina. Not proof — and the **third** separate thing pointing the same way, after
the sibling pair in the register and the Arlotta lodging with them in 1900.

### The 1910 census, Gadsden County, Florida — a clean negative

The Liguria sent Michele Donato and Giovanni Polistena to **Quincy, Florida** in February 1908. The
1910 census for the **whole county** lists **fifteen** people born in Italy, and neither man is among
them.

**Quincy is where they were going, not where they stayed.** That fits everything else: Giovanni
Polistena was back at Scilla to marry Nunziata Donato about 1916, and Michele Donato's household
stayed at Via Grotte. The 1908 crossing reads as **seasonal or short-term labour**, not emigration —
a different story from the one the tree implies by recording an arrival and nothing else.

---

## 13 September 2026, sixth run — the marriage act, and a mistake corrected

### Scilla, Matrimoni 1851, atto 13 — FOUR PARENTS IN ONE ACT

`an_ua2002614`, container `LD6brxB`, **image 15**, Num. d'Ordine 13. Promise **7 February 1851**
before Gaetano Ferrante, sindaco; church celebration **16 February 1851**.

> …sono comparsi nella Casa comunale **Francesco Arena** di anni **trentuno**, nato in questo Comune,
> di professione **marinaro**, **figlio di Filippo**, di professione **stessa**, e di **Domenica
> Costa**… E **Serafina Arlotta** di anni **venti**, nata in questo Comune, **figlia di Giovanni**,
> di professione **marinaro**, e di **Maria Costa**.

**Thirty-one on 7 February 1851 → born about 1819.** Act 186 of 1819 gives **25 November 1819**.
Exact.

- **Confirms** Filippo Arena and Domenica Costa from a second, independent document.
- **Adds** Filippo's trade: *professione stessa* — **marinaro**.
- **Adds two entirely new people at generation 7: GIOVANNI ARLOTTA, marinaro, and MARIA COSTA.**

**Three generations of sailors** — Filippo → Francesco Antonio → Rocco — with **Giovanni Arlotta** a
fourth alongside. Every man this act names works the water.

**And a third Costa.** Filippo married a *Domenica* Costa; Giovanni Arlotta a *Maria* Costa; their
great-grandson Rocco a *Generosa* Costa; and a *Lorenzo* Costa lodged with Rocco in New York in 1900.

### The mistake on the way, recorded

The Tavola's number column was first read as **19 and 20**. Acts 19 and 20 were opened and proved to
be Bruno × Calario and Papalia × Briganti. **This archive then wrote that the tavola must index some
other series bound in the same volume — and that was wrong.** The numbers are **13 and 6**. It had
misread its own digits and theorised about the document instead.

**The rule:** when a record does not match, **re-check your own reading before you theorise about the
record.** The previous session's note, which sent a future reader hunting a nonexistent *atti di
matrimonio* series, has been replaced.

### The charts now carry the corrections (item 15)

Until today the archive knew Rocco Arena's drawn parentage was wrong and said so in prose on four
pages, while `PersonTree` went on drawing the line to Orazio without a mark on it. The site was
quietly telling two stories.

**Fixed.** `data/disputed-edges.tsv` lists edges a read record contradicts; `PersonTree` marks those
nodes in red with a ⚠, replaces the provenance label with *"a record says otherwise"*, and prints a
caption under the chart explaining each one. Five edges over seven people:

- Rocco Arena ↔ Orazio Arena, and ↔ Giovana Zirilli
- Guiseppe Arena ↔ Orazio Arena, and ↔ Giovanna Zirilli
- Giovanni Polistena ↔ Giovanna Pontillo

**The tree is still drawn exactly as given.** This archive does not silently rewrite someone else's
research — it marks the edge and shows its working.

`/corrections` now also lists the **ten people the records prove and the export does not contain**,
four of them direct ancestors, since no chart here can ever show them.

---

## 13 September 2026, seventh run — FindMyPast, swept before it expires

Trial ends 16 September, so it was swept systematically. **Driven through the site's own GraphQL
endpoint** rather than clicked: `POST /titan/marshal/graphql`, operation `RecordSearch`, with
`root { search { recordSearch(filters, order, pageNumber) { numberOfRecords numberOfNextPages
records { id fields { fieldId value } } } } }`. `filters` are `[{field, values, variants}]` and
**`order` is required even as null** — omitting it returns a 500 from the upstream. The
`RecordMetadataId` filter restricts to a single record set. That turned twelve pages of clicking
into one loop.

### The find — the family's New York parish

| | |
|---|---|
| **Sarafina Arena** | baptised **1898**, **Our Lady of Loretto**, New York County |
| **Clementina Arena** | baptised **1901**, **Our Lady of Loretto** |

**Our Lady of Loretto was *the* Italian parish of Little Italy**, on Elizabeth Street — a few
minutes from the **Mulberry Street** address the 1899 manifest gives for Rocco. The archive now has
the street *and* the church.

**The transcripts are locked** behind a tier above the trial. They would carry the **godparents**,
who in an Italian parish are almost always kin. That is the most valuable thing still behind a
paywall.

Also new: **Clementina Arena, Ellis Island, 1921**, aged twenty — by then the family had gone home to
Scilla, so she was returning to the country she was born in. The tree has neither her nor the
crossing.

### The negatives, which are worth more than they look

- **The "Italy Births / Marriages / Deaths 1806–1900" sets DO NOT COVER SCILLA.** Clean test:
  **zero Polistena** across all three, for a surname with six emigrants in the Ellis index alone.
  FamilySearch-derived, Sicilian and northern, not Reggio Calabria. **Do not pay for this expecting
  Scilla.**
- **No Leonarda Bonanno marriage** in Italy Marriages, and no Mariano Mazza birth — though 110
  Nicotra marriages show the set does reach the Catania area. Rosario Mazza's marriage stays open.
- **No Rocco Arena in the 1910 US census**, which supports the family returning to Scilla between
  Antonino's birth in October 1902 and 1910.
- **Queensland Marriages stops at 1939**, before most of this family's Queensland marriages.
- **The Australian passenger index corroborated the NAA exactly** — the same five Prostamo, and
  **still no Domenica in 1951**. Two independent indexes now agree, which strengthens the reading
  that she travelled under her married name.

### Filippo Arena's marriage — not 1818, not 1819, and that deduces something

- **Matrimoni 1818** (`an_ua2002516`, container `LPaGar8`, Tavola 41–43). **This year's Tavola is
  alphabetised by the groom's GIVEN NAME** — A = Antonio, Antonino; C = Cosimo; D = Domenico, Diego.
  So Filippo sits under **F**, which holds Francesco Migliarino, Francesco Polimeni, **Filippo
  Pizzarello** and Francesco La Valle. **No Filippo Arena.**
- **Matrimoni 1819** (`an_ua2002520`, container `0AJEJ8b`, Tavola 75–79). **This year is alphabetised
  by SURNAME.** The A section holds exactly one entry — *Arlotta Grazio × Papalia Giovanna*,
  8 February. **No Arena.**

**The convention changes from year to year.** That is a trap: hunting "Arena" in the A section of an
1818-style table finds nothing and proves nothing. Recorded to memory.

**What the two negatives deduce.** Francesco Arena was born **25 November 1819**, so even a February
1819 marriage could have produced him — and neither year holds one. **The marriage is 1817 or
earlier, which means Francesco was not their first child.** There should be elder children of Filippo
Arena and Domenica Costa in the birth registers of **1816, 1817 and 1818** — arks `an_ua2002801`,
`an_ua2002803`, `an_ua2002805`, all already in `data/scilla-arks.tsv`. That is the next move, and it
is a bounded one.

### The Luisiana image, 2 August 1906 — the last unread manifest

`3:1:3Q9M-C95M-JS7N-Z`, 7607 × 5685, **S.S. Luisiana, list 19**, lines 25–29.

The five lines are **braced together** and the *going to join* column gives **one address for all of
them**:

> **"Domenico Melluso, 2173 First Ave, N.Y."**

Relationship words across the group: *brother* (or *mother*), **husband**, **father**, **father**,
*cousin*.

- **Domenica Anile was sailing to her HUSBAND** — which the tree already says, now confirmed.
- The two small boys were sailing to their **FATHER**.
- **The name column carries only two written surnames** — *Anile* against the women, *Melluso*
  against the children, with ditto braces. **That is exactly how the index handed a Melluso child an
  Anile surname.** The one-year-old on line 29, indexed as "Francesco Anile", is **Francesco
  Melluso**, Domenica's younger son. Not in the tree.

**And the address places them.** **2173 First Avenue is East Harlem**, not Little Italy — a mile and a
half uptown from the Mulberry Street where the Scilla Arena were living. **Two branches of one family
in two different Italian New Yorks**, seven years apart.

*Caveat recorded on the page: the exact line-by-line alignment of the relationship column is not
certain, because the brace spans several rows. The destination and the husband are.*

### The no-merge rule stops being a principle and becomes a finding

The archive's oldest rule is that it will not merge two records on a shared name. Until now that was
stated as caution. After a fortnight in the Scilla registers it can be stated as **evidence** —
`data/name-evidence.tsv`, surfaced on `/open-questions`:

- **Rocco Arena** — Scilla holds **two** born three years apart: act 60 of 1858 (son of *Santo*) and
  act 228 of 1861 (son of *Francesco Antonio*). Ellis Island adds four more of Scilla. The same town
  in the same years also produced a Rocco Arlotta, a Rocco Donato, a Rocco Polistena, a Rocco Costa
  and a Rocco Ciccone.
- **Giovanni Arena** — at least **three** distinct men inside forty years: the pescatore of act 230
  (b. c.1859, and in no Scilla register), the boy of act 1 of 1854, and an adult married to Maddalena
  Longordo fathering children in 1857 and 1860.
- **Domenico Arena** — **the best example in the archive.** Orazio Arena and Giovanna Zirilli named
  **two of their own sons Domenico** — act 180 of 1856 and act 46 of 1859. The first died and the
  name was given again. **One couple, one name, two people.** A records-matcher merges them without
  hesitating.
- **Filippo Arena** — grandfather and grandson, which the naming custom guarantees every second
  generation.
- **Salvatore Mazza** — one born 1873 at Piedimonte Etneo and dead at Catania in 1929; another a living
  person of Briatico, two provinces away.

### Rocco Arena's third crossing — the San Guglielmo, 11 September 1913

Statue of Liberty index, passenger `JNYK-G27`; image `3:1:3Q9M-C9TX-DCWN`, T715-2174 frame 296, line 3.

> **Rocco Arena**, 52, married, **US Citizen**, residence *"Citizen of the U.S. of A., New York"*,
> departed **Messina**, ship **San Guglielmo**, arrived **11 September 1913**

**Confirms the tree twice and corrects it once.** The tree gives him a departure from **Messina** —
right — and an arrival on **12 September 1913**. It was the **11th**.

Age 52 in September 1913 gives a birth about 1861 — the same answer the 1900 manifest gave, with the
same one-year overshoot against act 228's 20 December 1861. **A consistent internal bias, not a
contradiction.**

**Three crossings now known:** 1892 (per the 1900 census), 21 March 1900 on the *Trave*, and this.

**And he was not alone.** Four frames away on the same manifest — T715-2174, **frame 292, line 19** —
is **Rocco Polistena, 44, of Scilla**. An Arena and a Polistena off the same ship on the same day in
1913; a generation later Anna Arena's son Rocco married Angela Polistena.

### Rocco Arena's first crossing, dated — and a fourth statement of the sea trade

**United States, Italians to America Index, 1855–1900** (a set neither Antenati nor the Statue of
Liberty search surfaces):

| arrival | ship | from | age | occupation | |
|---|---|---|---|---|---|
| **24 May 1892** | ***Elysia*** | **Naples** | 31 | **Seaman** | `1:1:KDW1-VRX` |
| 10 Aug 1894 | *Suevia* | Naples | 33 | *Tailor* | `1:1:KDW1-VR6` — **candidate** |
| 21 Mar 1900 | *Trave* | Genoa | 39 | — | indexed there as **"Rocco-Vincenzo Arena"** |

**The 1892 record dates the tree's bare "1892" to the day.** The 1900 census gives the year and
nothing else; this gives the day, the ship, the port — and **Seaman**, a **fourth** independent
statement that this man worked the water, after *marinaro* in act 22 of 1893, *Sailor* on the Trave,
and *marinaro* for both his father and grandfather in the marriage act of 1851.

**The 1894 record is a candidate and is not merged.** Right age, right year — and 1894 is the year
the tree assigns a crossing to Anna Arena and Generosa Costa, so it may be where that stray date came
from, attached to the wrong people. But the occupation is **Tailor**. Passenger-list trades are
loosely taken and Arena is a common name.

Also noted, not yet pulled: a **United States City and Business Directories** entry for a Rocco Arena
in New York City, **1899–1900** — which would give a street address to set beside Mulberry Street.

---

## 13 September 2026, eighth run — Serafina Arlotta dated, and the Arena page rebuilt

### Scilla, Nati 1830, atto 2 — Serafina Arlotta

`an_ua2002840`, container `LaNd12r`, Tavola at images 119–125. The A section holds four entries:

> **2 · Arlotta Serafina · Giovanni, e Costa Maria · 13 Giugno**

**Born 13 June 1830**, she was twenty years and seven months on her wedding day — act 13 of 1851 says
**twenty**. Exact. Rocco Arena's mother now has a birth date, and **Giovanni Arlotta and Maria Costa
are documented twice over**, from two independent acts twenty-one years apart.

**And it corrects an age this archive was carrying.** Act 228 of 1861 makes Serafina **28**, which
would put her birth in 1833 — recorded here as such. She was **31**. Register ages are the loosest
thing in them, which is why a birth act beats an age every time.

The same A section carries *Arena Errico, di Bonaventura e **Terranova** Marianna* — where act 1 of
1833 gave *Orazio Arena di Bonaventura e **Romano** Marianna*. Same father, same wife's given name,
two different surnames for her. One of the two indexes misreads her; neither man is in this line.

### Two negatives, and a trap that enlarges a target

- **Matrimoni 1829** (`an_ua2002548`): alphabetised by surname and **the table opens at B**. No A
  section at all, so **no Arlotta groom in 1829**. Serafina was born June 1830, so the marriage is
  1829 or earlier; 1829 is now excluded.
- **Nati 1818** (`an_ua2002805`): **the same given-name trap as the 1818 marriages, in the birth
  register.** The Tavola is alphabetised by the **child's given name** — A is *Antonia, Antonino,
  Antonio, Anna, Angela* — so an Arena child sits under whatever forename he was given and
  **cannot be found by turning to A**. Locating Filippo Arena's elder children in 1816–18 means
  reading **all seven index openings of each year**, not one section. Still bounded, but four times
  the size this archive assumed. Written to memory.

### /arena rebuilt

The page was written before any of this fortnight's work and contained **zero** mentions of Filippo
Arena, Francesco Antonio, Serafina Arlotta or Domenica Costa. It claimed six generations from 1821,
all tree-derived. It now leads with the line **as the acts have it**, marks the three generations that
cannot be drawn on any chart here, carries the Orazio correction with all five supports, and replaces
the old assertion that the surname is common with the evidence for it.

---

## 13 September 2026, ninth run — SICILY

The Mazza are the archive's namesake and its oldest unfinished business. Calabria ran hot for a
fortnight while Piedimonte Etneo sat untouched. One afternoon on FamilySearch put that right.

### Rosario Mazza's death act — `1:1:XWTK-5R8Q`

*Italy, Catania, Catania, Civil Registration (Tribunale), 1866–1929*

> **Rosario Mazza**, **79**, *contadino*, born **Piedimonte Etneo**, died **15 November 1924** at
> **Presa, Piedimonte Etneo** — certificate **15**
> father **Mariano** · mother **Maria Catalano** · wife **Leonarda Bonanno**

- **The tree gives him no death at all.** Now dated.
- **The tree says born 1850. He was born 1845** — and this archive had *already derived 1845* from
  the ages in the marriage proclamations of 1898, 1902 and 1910. **The death act agrees with the
  reconstruction and not with the tree.**
- **Trade: *contadino*.** Which sets the two halves of this family against each other exactly — four
  generations of **Arena sailors** on the water at Scilla, and the **Mazza contadini** on the
  mountain at Piedimonte.

### The name line stops being an inference

The archive reached **Mariano Mazza × Maria Catalano** by reading *"di Mariano"* off marriage
proclamations and assembling a generation nobody had claimed. Careful work — and still an inference.

**Rosario's death act names both of them outright.** The deepest Sicilian generation is now a
documented fact.

### A son nobody had

The Acireale diocesan registers name Rosario Mazza and Leonarda Bonanno as parents of a
**Marianum Mazza** — a son called for his paternal grandfather, exactly as custom predicts of a first
son. Not in the family tree.

### Why "Rosario" finds nothing in the parish register

Piedimonte Etneo's parish marriage register runs **1777–1911** and is in the full-text corpus, so the
1870 marriage ought to be reachable. **It is not.**

- **These registers are in Latin. Rosario is *ROGERIUS*.** Salvatore's 1898 parish marriage reads
  *Salvator Mazza*, son of ***Rogerius* Mazza** and *Leonarda Bonanno*.
- **And even "Rogerius Mazza" returns zero**, because the OCR of the hand is close to unusable. What
  works on these images is the **AI-extracted household index**, not the page transcript.

The marriage is very probably there. **It will have to be browsed, not searched.**

### A two-way conflict becomes a three-way one

The same parish record names Maria Nicotra's mother **Venera Cosentino**. The archive already held
**Monti Venera** (1898 civil proclamation) and **Venera Cassaneti** (Queensland death index).
**Three surnames for one woman**, only the given name *Venera* constant. *Cassaneti* and *Cosentino*
may be one word badly read twice. Unresolved — and worse than it was this morning.

### Browsing the parish register for the 1870 marriage — cornered, not caught

**The act is not found. The range is now pinned to twenty openings.**

Film **007490025**, Piedimonte Etneo parish registers, **2,976 images**. Calibration by reading pages:

| image | year |
|---|---|
| **919** | **1898** — Salvatore Mazza's marriage |
| **849** | **1888** — entries 65–70 |
| **723** | **late 1869** — entries 74–79, *Die 22 Novembris 1869* |

About **seven images to the year**, so 1870 opens at roughly **image 724–726**, and the marriage —
which their eldest child dates to about 1870–72 — should lie in **images 724–745**.

**Navigation notes, because they cost time to learn:**
- **`?i=N` does NOT move the viewer** — it reverts. The **ark** in the URL is what identifies an image.
- The **"Enter Image number" box does work**, but commits on **click or blur**, not on Enter, and the
  URL lags behind the viewer.
- **The fast way to scan is not the Latin page.** It is the **AI-extracted image index** below the
  viewer, which tabulates Name, Father's Name and Mother's Name for every entry on the opening.

### Four spellings of one father — and the missing son found

The Acireale registers transcribe Rosario Mazza differently almost every time:

| as written | child |
|---|---|
| **Rogerius** Mazza | Salvator |
| **Rosarius** Mazza | **Horatius** (Orazio) |
| **Joannes** Mazza (with *Leonora* Bonanno) | Joannem (Giovanni) |
| **Gaspare** Mazza | **SANTO** |

**The last one matters.** *Santo Mazza* is one of the two sons this archive found missing from the
family tree, and here he is in a parish record — under a father's name that reads **Gaspare**.

**In these registers the given name is unreliable and the WIFE'S NAME is the stable handle.**

## 13 September 2026 — Piedimonte Etneo: the marriage act, then the birth act

**The parish register was the wrong door.** Film 007490025 was browsed to the calibrated window
(images 724–745, ~7 images/year) and the pair are not there; the film's own AI index holds no
marriage for Rosario/Leonarda at all, only four Leonarda Bonanno entries, all of her as a *mother*.
The reason is structural: **civil registration began in the south in 1866**, so a marriage of c.1870
is a *civil* act, held by the comune and digitised on Antenati — and the civil act is the one that
names all four parents. Record the wrong turn, not just the right one.

**Piedimonte Etneo, Matrimoni 1871, atto 14** — ark `an_ua83392`, container `0A4r3KW`, images 13–14.
30 April 1871, 4 p.m., casa comunale, before Barone Mariano, sindaco.
*Rosario Mazza* and *Leonarda Bonanno*, both **celibi**, both born and resident at Piedimonte Etneo,
both **braccianti**; he entered as 26, she as 26.
- his parents: **Mariano** and **Maria Catalano**
- her parents: **Gaetano** and **Anna Cavallaro** ← named for the first time anywhere
- witnesses: Salvatore Greco, 38, calzolaio; Antonino Di Lava fu Giuseppe, 46, bracciante
- act 15 follows at 4.30 p.m. the same day.

**Piedimonte Etneo, Nati 1845, atto 64** — ark `an_ua72387`, container `w99Qroa`, image 66.
Born **2 June 1845** at 11 a.m., *nella casa di loro abitazione*; declared by **Mariano Mazza,
36, bracciale**, before the sindaco Antonino Grassi; mother **Maria Catalano, 36**; baptised the
same day, the parroco of the Chiesa Maggiore returning the notice at once; named **Rosario**.
So **Mariano Mazza b. c.1809** and **Maria Catalano b. c.1809**.

Three registers seventy-nine years apart — birth 1845, marriage 1871, death 1924 — name the same
couple as Rosario's parents. The deepest Sicilian generation is no longer an inference from anything.

One honest note: the marriage act enters Rosario as *d'anni ventisei*; the birth act makes him 25
and 11 months that day. Declared ages run a year out routinely. Believe the birth act.

### Method won here

1. **Container ids without tripping the rate limit.** From a page already loaded on the antenati
   origin, `fetch('https://antenati.cultura.gov.it/ark:/12657/<ark>', {credentials:'include'})`
   and regex `containers/([A-Za-z0-9]{7})` out of the HTML. Five volumes in one call, 5 s apart,
   no 403 — where five *navigations* would have locked the session out for 20 minutes.
2. **The Piedimonte restaurazione birth index is not a tavola.** It is a ruled table of the whole
   year **in act order**, six openings long, with columns: child | comune | **both parents** | day.
   That makes it a finding aid for a *couple*, not just for a child: read the parents column down a
   year and you have every child that couple had in it.
3. **Calibrating an act to an image.** In these volumes one act = one opening, and the right-hand
   page carries the ATTO DI NASCITA. Image 70 held act 68, so image ≈ act + 2. One sample page
   located act 64 exactly.
4. **Antenati shoots some openings twice** — once with the archivist's DUPLICATA card on the page
   and once without. Image 12 and image 13 of the 1871 marriages are the same opening; the second
   is the readable one. If a card is covering the text, try the next image before giving up.
5. The whole Piedimonte restaurazione Nati series (serie **72189**, 50 volumes, 1820–1863) is in
   `data/pe-arks.tsv`, pulled in one page load with `&s_size=100`.

### Next, and now cheap
- Sweep the parents column of Piedimonte Nati 1830–1863 for **Mazza Mariano / Catalano Maria** —
  Rosario's brothers and sisters, six page-loads a year.
- **Matrimoni restaurazione** for Piedimonte: Mariano Mazza × Maria Catalano married before 1845,
  probably c.1830–40. That act would give *Mariano's* parents — a seventh generation.
- Gaetano Bonanno × Anna Cavallaro's marriage, likewise, and Leonarda's birth (she is 26 in 1871,
  so c.1845 — the same volumes).

### The sweep that followed, and what it found

**Marriage indexes, Piedimonte Etneo, 1830–1845 — sixteen years read.** Method: the spouse-name
column is at a fixed fraction of the page width, so `tools/pe_sposi.py` cuts just those strips and
montages four of them side by side. A year is one or two images instead of six.

Result: **exactly one groom called Mazza Mariano in sixteen years — act 17 of 1836.** The index
gives all four parents:

- **Mazza Mariano** × **Catalano Agata**, of Piedimonte
- his parents: **Mazza Orazio** and **Pulvirenti Giuseppa**
- her parents: **Catalano Carlo** and **Cardile Maria**
- celebrated 8 [August] 1836

**Recorded as a LEAD, not a fact.** The bride is *Agata*; the 1845 birth act and the 1924 death act
both call Rosario's mother *Maria* Catalano. Three readings fit: a second marriage; a *Maria Agata*
written down each way; or a different man. Against that: it is the only such marriage in sixteen
years, the surname is right, and **Rosario named a son Orazio** (parish register: *Horatius*, son of
*Rosarius* Mazza), which is where the name would come from if his grandfather were Orazio Mazza.

**What would settle it:** the act itself (the groom's age — ours is 27 in 1836), or the
**Matrimoni, processetti** series for 1836, which holds the spouses' own birth certificates.
Piedimonte has 20 processetti volumes in serie 72189. Neither has been read. Locating act 17 inside
the 1836 volume is awkward: the acts are *solenne promessa* forms whose printed act-number box is
blank on the verso, so it needs a scan of the left-hand promessa text, not the number box.

**Birth indexes read entire: 1844 (128 births) and 1846 (146 births) — NO MAZZA AT ALL.** 1845 has
two: Rosario at act 64, and Alfio at act 90, son of *Innocenzo Mazza and Domenica Cavallaro*. Across
1830–45 the Mazza appear in the marriage indexes four times, three as brides (Domenica 1842 to Pietro
Sorbello; Alfia 1844 to Mariano Sorbello). **The Mazza were a small family at Piedimonte** — which
makes the 111 unjoined Mazza in the tree *less* likely to be cousins from there, not more.

**Also checked and negative:** Antenati's own name index (`/search-nominative/`) does **not** cover
the province of Catania — 11,632 indexed Mazza and not one from Piedimonte or anywhere in Catania.
These registers have to be read, not searched.

Arks and containers for both series are in `data/pe-arks.tsv`; marriage serie (restaurazione) is
**72189**, arks sequential: `ark(Y) = an_ua72240 + (Y − 1820)`, verified 1820–1863.

## 13 September 2026 — Scilla, act 76 of 1854: the last open Arena question closes

**The method that got it.** The 1854 Tavola carries no act numbers. In this volume there are **two
acts to an opening**, and calibrating on the printed *Num. d'ordine* against the act dates gives
`act = 66 + 2*(image-36)` — images 30/34/38/42/46 hold acts 55/63/71/79/87. Late April lands at
images 39–41.

**Scilla, Nati 1854, atto 76.** 30 April 1854, nine at night, before the sindaco Francesco
Palmisano. Declarant **GIOVANNI ARLOTTA, figlio del fu DOMENICO, di anni SETTANTACINQUE, MARINARO**
— the child's own maternal grandfather. Child born that morning at nine in the house of the spouses,
to **SERAFINA ARLOTTA, 22**, and **ANTONIO ARENA, 34, marinaro**; named **GIOVANNI ARENA**.
Witnesses D. Rocco Ilà, *civile*, and Pietro Morabito, *scrivente*.

**Two corrections to this archive.** The Tavola reads *Arena Giovanni di Antonio e Arlotta **Rosa**,
20 April*, and on that this site said the mother was a Rosa Arlotta, so the boy was Rocco's cousin.
The act says **Serafina** and says the **thirtieth**. Francesco Antonio Arena b. 25 Nov 1819 is
exactly 34 in April 1854; Serafina b. 13 June 1830 is 23y10m, entered as 22. *Antonio Arena* is
Francesco Antonio with the first name dropped, as in 1853 and 1861.

→ **Giovanni Arena is Rocco Arena's full brother.** The 1899 manifest ("brother Rocco", Anna his
*niece*) is documented at both ends.

→ **DOMENICO ARLOTTA** — named only as *il fu Domenico*, dead before April 1854. A
great-great-great-great-great-grandfather of the two children, and the deepest name on the Calabrian
side. **Giovanni Arlotta b. c.1779**, previously undated.

→ Four generations of sailors in a line: Domenico Arlotta → Giovanni Arlotta → Francesco Antonio
Arena → Rocco Arena.

### Scilla 1818 read entire, and a structural finding about the volumes

The **whole 1818 Tavola** (189 births, six openings) was read, not just the A section. The only
Arena child in the year is **Luisa Arena, of Pietro and Teresa de Nizza, 3 March** — **no child of
Filippo Arena**. Also present that year: Arlotta as parents (act 161 Rocco Pizzarello of Santo e
Dom.ca Arlotta; act 177 Santa Arlotta of Ant.o e Fran.ca Pizzarello), and a *Maria Mazza* as a
mother at act 74.

**The structural finding: Scilla's restaurazione registers have no index before 1818.** The birth
volumes of **1816 (112 openings) and 1817 (100 openings)** end in acts — there is no Tavola at all.
Neither do the **marriage** volumes of 1816 and 1817; the first marriage Tavola is 1818. So
Francesco Arena's elder siblings, and Filippo Arena × Domenica Costa's marriage, cannot be reached
by index: they need either a full read of ~200 openings or the parish registers.

That also bounds **Giovanni Arlotta × Maria Costa**: he is 75 in 1854, so born c.1779. A marriage in
the civil window 1816–1828 would make him 37–49 — which reads as a *second* marriage — and anything
earlier is pre-civil and parish-only.

## 13 September 2026 — Scilla civil marriages: the coverage note was wrong, and it cost three searches

**The correction.** This archive recorded Scilla's Antenati marriages as "restaurazione to 1865,
then 1905–1913". The *Stato civile italiano* series (**serie 16594786**) actually holds:

| tipologia | volumes | range |
|---|---|---|
| Matrimoni | **48** | **1866–1913, unbroken** |
| Matrimoni, pubblicazioni | 46 | the banns — name the parents |
| Morti | 81 | |
| Cittadinanze | 51 | |
| Nati | 39 | 1866–1904 |

Arks are **not** computable (they step by 2, then by 1, and 1911–13 sit at a *lower* ark than 1910).
The full list is in `data/scilla-arks-italiano.tsv`. Every volume ends with an **Indice Annuale**
pairing both spouses against the act number, in surname blocks.

**Scilla, Matrimoni 1885, atto 73 — 12 September 1885.** *Arena Giuseppe*, 25, **marinaro**, born
Scilla, **figlio di FRANCESCO ANTONIO e di SERAFINA ARLOTTA** × *Martello Maria*, 24, **filatrice**,
**figlia di PAOLO, residente in AMERICA**, e di *Giovanna Chirico*. Witnesses Bellantoni Domenico 45
*civile*, Ciccone Candeloro 45 *guardia*. Both spouses illiterate.

**Scilla, Matrimoni 1885, atto 86 — 29 October 1885, 10.53 a.m.** *Arena Giovanni*, **31**,
**marinaro**, born Scilla, **figlio di ANTONIO e di SERAFINA ARLOTTA** × *Russo Concetta*, **26**,
**filatrice**, **figlia di LEONARDO e di ANGELA BAGNATO**. Witnesses Cardona Antonio 30 *civile*,
Minasi Francesco 31 *proprietario*. *Meno della sposa perché illetterata.*

→ **Two of Rocco's brothers married seven weeks apart in 1885.** Act 73 writes the father's name out
in full, which proves *Antonio Arena* = Francesco Antonio.

→ **Three Giovanni Arena collapse into one.** 31 in Oct 1885 = b. 1854 = act 76 of 30 April 1854 =
the *pescatore* of act 230 of 1892 (entered as 33, three years out) = the 1899 manifest's "brother
Rocco". **The birth search failed because it trusted a declared age** and read 1857–1860 instead of
1854. Retracted in `data/name-evidence.tsv` and on `/scilla`.

**A genuine second Giovanni Arena stays apart:** act 94 of 1885 marries *Filippo Arena*, 28,
*pescatore*, **figlio del fu GIOVANNI e di NATALIZIA LONGORDO** — right name, right age to be Rocco's
eldest brother, wrong parents. At least four Arena households at Scilla in 1885.

**Rocco Arena × Generosa Costa — nine years read, not found.** Indexes read for 1885, 1886, 1887,
1889, 1890, 1891, 1892, 1893, 1894. **1888 cannot be read**: the volume carries the archivist's slip
*VOLUME DANNEGGIATO DALL'UMIDITÀ — VOLUME LACERO — IMPOSSIBILE FARE MEGLIO*, and the damage falls
on the top-left of the index where the A entries are. 1888 is the open year and fits the census's
"married ten years" within two. Beware *Arena Rocco Maria × Lico M. Concetta*, act 12 of 1891.

**Now unblocked by the coverage correction, and unsearched:** Michele Donato's marriage (c.1875–77),
Giovanni Polistena × Nunziata Donato, and the whole *pubblicazioni* series, which names parents.

**Calibration for the 1885 volume:** two acts to an opening, `act = 37 + 2*(image-20)`, the left page
carrying the odd act. Acts 73→img 38, 85/86→img 44, 93/94→img 48, 103→img 53.

## 13 September 2026 — America, the Ellis index rebuilt, and a lodger re-read

**The Statue of Liberty search has been rebuilt.** The old `POST /wp-admin/admin-ajax.php` with
`action=passenger_quick_view` and a hard-coded nonce is dead (400, body `0`). A search is now a plain
GET: `/arrival-result/?first_name=X&last_name=Y&arrival_year_from=1790&arrival_year_to=1974`, and the
detail comes from the Quick View panel in the DOM. `residence_place` returns **zero** unless picked
from its autocomplete — leave it blank and filter rows on `/Scilla/i`. Written to memory.

**The 1900 census household has two brothers in it.** Lodger **John Arena, 42** in Rocco Arena's
household reads as Rocco's own brother **Giovanni**, who landed 23 May 1899 aged 45 *with Rocco's
daughter Anna* (entered on the line above as his *niece*) and was still there in June 1900. Age four
years low, the same error and direction as the "33" in the 1892 act. **Stated as an inference** —
the census gives no relationship for lodgers.

That is now the **fifth** strand on the same man: birth act 1854, marriage act 1885, son's birth act
1892, manifest 1899, census 1900.

**Negatives worth keeping.**
- *Clementina Arena, 1921* — **not found**. The only Arena of Scilla arriving in 1921 is a
  **Clemente Arena, male**, 26, b. c.1895, single, *San Giovanni* ex Messina, 1 April 1921.
- *Rocco Arlotta, the lodger* — Ellis holds exactly two Rocco Arlotta of Scilla, **16 May 1898**
  (aged 32, b. 1866, single, *Spartan Prince* ex Naples) and 5 May 1904. The 1898 man is **nine years
  older** than the census lodger's 23. A near miss, not a match.
- *Lorenzo Costa, 24* — 674 of the name indexed, **none from Scilla**.
- *Antonino Arena* — 727 of the name indexed, none from Scilla; and a man born in New York in 1902
  would only appear if he went to Italy and came back.

**Not reached:** a US city directory entry for Rocco Arena, New York 1899–1900. The directories are
behind logins this session did not use, and nothing free covers them.

**Nunziata Donato's death act (Scilla 1975 no. 30)** is inside the closed period, so it is the
comune's, not Antenati's. A drafted request — with the Italian letter — is at
`notes/requests/scilla-donato-1975.md`. **The cheaper alternative is now open**: Michele Donato's own
marriage is c.1875–77 and the Scilla marriage series runs 1866–1913 unbroken, so his comune of birth
can be had for free from an act nobody has looked at yet.

**The "111 unjoined Mazza" is retired.** `build_components` reports 10 components, one of 581. The
Mazza sit in five descent groups; the largest, 110 people, is on the spine. **Eight people in four
groups** remain apart, all undated and placeless — and the Piedimonte registers argue they are not
cousins from there, because the Mazza were few there.

## 13 September 2026 — Scilla, Matrimoni 1888 atto 63: Rocco Arena's own marriage act

**Scilla, December 1888**, ten in the morning, before **Minasi Francesco**, sindaco.
1° **ARENA ROCCO**, *marinaro*, born and resident Scilla, **figlio di FRANCESCO ANTONIO** e di
**SERAFINA ARLOTTA**. 2° **COSTA GENEROSA**, *filatrice*, born and resident Scilla, **figlia di
ANTONIO** e di **ANNA ARLOTTA**. Day of month and both ages are under an ink blot; month and year
are clear.

→ **The parentage correction now rests on the man's own act.** Five circumstantial supports are
replaced by a direct statement. Nothing stronger exists.
→ **Generosa Costa's parents, for the first time: Antonio Costa and ANNA ARLOTTA.** Rocco's mother is
an Arlotta and his wife's mother is an Arlotta — the two families are tied twice, which very likely
explains the **Rocco Arlotta** lodging with them in Manhattan in 1900, and raises the real
possibility that **Rocco and Generosa were cousins**. Untested.
→ **The census is out by eighteen months.** "Married ten years" in June 1900 → 1890; the act says
December 1888.
→ Four Costa in one line now: Domenica, Maria, Antonio, Generosa.

### How it was found with the index destroyed — a method worth keeping

The 1888 marriage index carries the archivist's slip *VOLUME DANNEGGIATO DALL'UMIDITÀ / VOLUME
LACERO / IMPOSSIBILE FARE MEGLIO*, and the damage falls on the top-left, exactly the A entries.

1. **The banns are a separate series with their own index.** 46 volumes of *Matrimoni,
   pubblicazioni* (list in this file, ark 1888 = `an_ua16594926`). The 1888 banns index **survives**,
   and under A reads `Arena Rocco / Costa Generosa`. Number lost to the stain — but the year was now
   certain.
2. **The acts index themselves in the margin.** `tools/margin_names.py` cuts the boxed margin (act
   number + both names) from each opening and montages them: forty-five openings, sixty-six acts,
   **four images**. Act 63 on image 33.

**Rule: a damaged index is not a dead end.** There is nearly always a second index of the same
events; failing that, the acts index themselves in the margin.

**Two other Rocco Arena in the same volume**, for whoever comes next: act 13 of 1888 marries a
*Rocco Arena, giornaliero*, son of a mother **Antonia Renda**; act 12 of 1891 marries an *Arena Rocco
Maria* to a *Lico*. Neither is ours.

### Also today
- **FindMyPast is signed out** — the trial lapsed; the GraphQL endpoint redirects to auth. Logging in
  needs the account holder. Recorded in `data/findmypast.tsv` with what is still wanted there.
- **A correction within the hour**: `/crossings` briefly said Clementina Arena's 1921 crossing was
  not found. FindMyPast already had it (`US/PASS/NY/ELLIS2/000191616/3`). The Statue of Liberty index
  does not surface her under that name. **Two free indexes of the same manifests disagree about who
  is in them** — a negative in one is not a negative.

## 13 September 2026, late — the Piedimonte sweeps, and two volumes that are simply gone

**Piedimonte marriages, 1820–1845 — the whole civil series, twenty-six years, ~500 marriages.**
**Exactly one groom called Mazza: Mariano, act 17 of 1836.** Two consequences: the 1836
identification has no rival candidate at all, and **Innocenzio Mazza did not marry at Piedimonte
either** — so the cousin question cannot be settled from this series. He married before 1820
(parish-only) or in another comune. Arks/containers for 1820–24 added to `data/pe-arks.tsv`.

**Mariano Mazza's birth act cannot exist.** He is 30 in 1836 and 36 in 1845 → born c.1806–09.
Piedimonte civil registration begins **1820**. His baptism is a parish record in the Chiesa Maggiore
books; the Acireale diocesan films are the only place. Same for **Gaetano Bonanno** (c.1807),
**Anna Cavallaro** (c.1805) and **Giuseppa Pulvirenti** (60 in 1836, so c.1776). Struck off the list.

**Mariano's death — window bounded, first five years read.** Salvatore's birth act of January 1873
says «Rosario Mazza **DI** Mariano» — *di*, not *fu* — so **Mariano was alive in January 1873**, aged
about 64, and dead by 1924. Piedimonte *Morti* italiano is sequential: `ark(Y) = an_ua83439 +
(Y−1866)`. The M block read for **1873, 1875, 1876, 1877** — no Mazza Mariano.

**1874 cannot be read at all.** The volume carries *PAG. ONDULATE / PAG. MACCHIATA / PAG.
TRASPARENTE / TUTTO IL VOLUME / IMPOSSIBILE FARE DI MEGLIO*, and the index is a black wash. That is
the **second** volume lost this way today, after the Scilla marriages of 1888 — where the banns
rescued it. There is no second index of Piedimonte deaths, so 1874 stays dark unless the acts
themselves are read.

→ So Mariano died in 1874, or after 1877. 1878 onward unread.

**Piedimonte deaths, the series:** restaurazione *Morti* 48 volumes 1820–1863 (an_ua72285 ff.);
italiano *Morti* from 1866, arks sequential from an_ua83439.

## 13 September 2026, later — the four located acts

**Calibration for Scilla death volumes:** **four acts to an opening**, in the order left-top,
left-bottom, right-top, right-bottom. 1891: `act = 149 + 4*(image − 40)`.

**Scilla, Morti 1891, atto 134 — ARENA FORTUNATO.** 1 October 1891, 9.05 a.m., before D'Amico
Gaetano. Two *becchini* (Ignazio Fontana 48, Antonio Caroleo 38) declared that at 3.30 that morning,
at **Via Grotte 70**, died **Arena Fortunato, *di giorni dieci*** — born in this comune of
**GIOVANNI, pescatore**, and **CONCETTA RUSSO, filatrice**. Witnesses Perina Giuseppe 57 and
**Arlotta Giuseppe 55**, both *pescatori*.
→ **A son of Rocco's brother, born ~21 Sept 1891, dead at ten days. Not in the tree.**
→ Fixes the household at **Via Grotte** — where Giuseppe is born at no. 75 thirteen months later —
and confirms Giovanni as *pescatore*, as act 230 of 1892 has him.

**Scilla, Morti 1893, atto 5 — ARENA RAFFAELA. Lead closed, negative.** 6 January 1893, Via
Acquagrande 60: **Raffaela Arena, 61, *filatrice***, daughter of **the late Antonio Arena,
pescatore**, and **the late Teresa Pontillo, filatrice**; **widow of Perina Rocco**. A separate
household. *Francesco Antonio Arena's death is still unfound.*
→ Keep two things: **Pontillo** is a real Scilla surname (bears on the Romano/Pontillo question), and
the Arena were spread along **Via Grotte** and **Via Acquagrande** (Anna Arena b. no. 41, 1893).

**Eight years of death indexes read (1889–1896)** and neither Francesco Antonio Arena nor Serafina
Arlotta appears. Both alive December 1888 (he ~69, she ~58). **They died 1897 or later.** Other
households seen: Arena Orazio *fu Antonio* (1895/133), Arena Domenica *di Santo* (1895/140), Arena
Eugenia *fu Carlo* (1896/48), Arena Rosa *di Giuseppe* (1896/17), Arlotta Domenico *di Giovanni*
(1895/2), Arlotta Teresa *fu Vincenzo* (1895/32).

**Scilla Matrimoni 1885, act 103 — not an ordinary wedding.** Image 53 is a **Parte II** section:
marriages celebrated **abroad** and transcribed at Scilla, with a *Casa Consolare* certificate, the
countersignature of the **Ministero degli Affari Esteri**, and banns published on two Sundays in one
country and two in another. **The high act numbers in these volumes are transcriptions**, and by
1885 Scilla was already registering marriages made overseas — the same year Maria Martello's father
was *residente in America*, seven years before Rocco first sailed.

**1888 banns act — not located.** The *pubblicazioni* volume's last images (45–49) are a **second
sequence numbered from 1 again**, dated across 1888 — a Parte II of its own. The main series runs
earlier in the volume. Since the act only corroborates what the marriage act already states, it was
left; images 30–44 are the place to look.

## 14 September 2026 — two more acts, and the Via Grotte neighbourhood

**Calibration, Scilla Morti 1895:** four acts to an opening; `act = 69 + 4*(image − 20)` is right at
image 20 but drifts by one opening lower down — check the printed *Numero* before trusting it.

**Morti 1895, atto 133 — ARENA ORAZIO.** 31 August 1895, 10.30 a.m., **Via Acquagrande 70**. Aged
**65**, *pescatore*, son of **the late ANTONIO, proprietario**, and **the late SERAFINA DELUCA,
filatrice**; **husband of CONCETTA MARIA NESTRO**. Declared by becchini Sgarlata Giovanni 56 and
Tesoriere Domenico 39; witnesses Perina Raffaele 65 and **Sofi Michelangelo 62**.
→ **Not the tree's Orazio Arena** (whose wife is Giovanna Zirilli). A third Arena household, born
c.1830 — the right generation to be mistaken for Francesco Antonio, which is probably how the tree's
error began.
→ **Three Serafinas now**: Serafina Arlotta (ours), Serafina Deluca (here), Serafina Bellantoni (act
2). *A given name is not an identification* — this archive has been caught by that twice.

**Morti 1895, atto 2 — ARLOTTA DOMENICO**, nine months old, **Via Grotte 60**, son of Giovanni
Arlotta *marinaro* and Serafina Bellantoni. Witnesses **Romano Francesco 60** and **Sofi Nunzio 53**.
→ Not our Giovanni Arlotta (b. c.1779). **The address is the finding.**

### Via Grotte 60, 70, 75

The Arlotta at 60. Giovanni Arena and Concetta Russo losing Fortunato at 70 in 1891. Their Giuseppe
born at 75 in 1892. **The Arena and the Arlotta were a few doors apart in one lane** — which explains
the Arlotta witnesses, the Arlotta who declared Giovanni Arena's birth in 1854, and the Rocco Arlotta
lodging with Rocco Arena in Manhattan in 1900. Rocco's own daughter Anna was born round the corner at
**Via Acquagrande 41**, and Orazio Arena died at **Via Acquagrande 70**.

**Also:** `/what-changed` brought up to date, and the two comune requests consolidated into one letter
at `notes/requests/scilla-comune.md` (the Polistena × Donato marriage of c.1916 and Nunziata Donato's
death act of 1975 — both inside the closed period).

### The banns of 1888, and the cousin question answered

**Scilla, Pubblicazioni di Matrimonio 1888, no. 63** (ark `an_ua16594926`, container `Lepl4ey`,
image 36 left; found by margin scan of images 30–39). **18 November 1888, 9.36 a.m.**, before
**Minasi Luigi**, assessore. First publication that Sunday, second on the 25th; marriage in December.

- **FRANCESCO ANTONIO ARENA, in person, alive, 68, *pescatore*, resident Scilla.** Born 25 Nov 1819 →
  a week short of 69. **Exact**, and the *last confirmed sighting of him alive* (ink faded; the word
  reads *sessantotto*).
- **SERAFINA ARLOTTA, *filatrice*, resident** — a trade for her for the first time, and alive.
- **GENEROSA COSTA, 20, *filatrice*** → b. c.1868. **ANTONIO COSTA, 48, *pescatore*** → b. c.1840.
  **ANNA ARLOTTA, *filatrice***.
- Witnesses **Musco Emanuele, 48, *civile*** and **Panebianco Filippo, 54, *pittore***.

**And the sworn clause:** *non ostare al loro matrimonio alcun impedimento di parentela o di
affinità*. Under the law of the time **first cousins required a dispensation** — precisely such an
impediment. **Rocco Arena and Generosa Costa were not first cousins.** The question this archive
raised on finding Anna Arlotta is answered, in the negative.

**Method note:** the banns volume's tail (images 45–49) is a *second sequence numbered from 1* — a
Parte II. The main series runs earlier; no. 63 sits at image 36.

### The death sweep, continued — and the lane

**Scilla, Morti 1891, atto 22 — DONATO MARIA.** 17 February 1891, 9.15 a.m.; becchini **Marcello
Caroleo 71** and **Rocco Furfari 61** declared that at 4.30 the previous afternoon, at **Via Grotte
21**, died **Maria Donato, *di mesi ventotto***, born in this comune of **MICHELE, *pescatore***, and
**MARIA SOFI, *filatrice***. Witnesses **Nostro Ferdinando 53** and **Perina Giuseppe 57**.
→ **Maria Donato, b. c. October 1888, d. 16 February 1891.** A sister of Nunziata the tree lacks.
→ Gives **Michele Donato a trade (*pescatore*)**, the address **Via Grotte 21**, and shows him alive
in February 1891 — consistent with act 162 of July 1892 where he is 36.

**The Via Grotte households.** 21 the Donato; 60 the Arlotta (Giovanni × Serafina Bellantoni); 70
Giovanni Arena × Concetta Russo — *and* Antonino Nostro × Domenica Calabrese six weeks earlier, so
70 is a tenement; 75 the same Arena couple. The same witnesses recur: **Arlotta Giuseppe 55** and
**Sofi Michelangelo 56** at both Via Grotte 70 deaths of 1891; **Perina Giuseppe 57** at the Arena
child and the Donato child.

**Francesco Antonio Arena and Serafina Arlotta — twelve years of death indexes, neither of them.**
A block read for **1889–1900 and 1902**. The banns of Nov 1888 put him alive at 68 and her working.
So: 1901, 1903, 1904 unchecked, or later, or they left. Series runs to 1943.

**One loose end.** The **1898** index carries a line **"Arena Francesco Giovanni" with no register
number** — blank where every other line has a figure. Our man is Francesco *Antonio*, so probably
somebody else; but it cannot be opened from the index and it is the only Arena Francesco in thirteen
years. It needs a margin scan of the 1898 acts.

**Index format note:** from 1899 the Scilla death index gains a **PATERNITÀ** column of its own, and
from 1900 a *Num. d'ordine* as well — so a single index line gives name, father, and act number.

### The 1898 loose end, closed by arithmetic rather than a sweep

The index line "Arena Francesco Giovanni" looked to have a **blank register column**. It was not
blank: **the name runs to three given names**, spills to the next line, and the number sits beside
the overflow. And it needed no margin scan — **entries within a letter block are in act order**, so
a line between 88 and 91 could only be 89, 90 or 91, and `act = 33 + 4*(image−10)` puts all three on
**one opening** (image 24).

**Scilla, Morti 1898, atto 91.** 30 June 1898, 4.15 p.m., **Via Acquagrande 30**: died **Arena
Francesco, *di mesi dieci compiti*** — born in this comune of **GIUSEPPE, *pescatore***, and **MARIA
MARTELLO, *filatrice***. Becchini Sgarlato Giovanni 54 and Tesoriere Domenico 44; witnesses Perina
Restato 33 and **Pontillo Onofrio 40**, both *pescatori*.

→ Giuseppe Arena and Maria Martello married 12 September 1885 (act 73). So this is **a nephew of
Rocco Arena**, born c. August 1897, dead at ten months. Not in the tree.
→ **The margin gives his name in full: FRANCESCO GIOVANNI ROCCO.** His paternal grandfather was
*Francesco* Antonio Arena; his uncles were *Giovanni* and *Rocco*. **One infant carries all three** —
corroboration of the sibling group from a direction nothing else has offered: not a register entry
about them, but what they chose to call a child.
→ Giuseppe Arena is a **pescatore** here, where his marriage act of 1885 called him *marinaro* — the
same shift his father Francesco Antonio shows between 1861 and 1888.

**Note on the shared repo.** Two builds failed during this run and neither was this archive's doing:
a race while another session reinstalled `@daviddef/archive-kit` into `node_modules`, and then a
`package.json` change adding `--data src/data` to `check:living`, which the installed kit's
`checkliving.py` does not yet accept. `astro build`, `searchindex`, `sitemap` and `check:kit` all
pass — 1,115 pages, 2,329 ids, clean. `site/package.json` has been left uncommitted for whoever owns
it.

### Michele Donato did not marry at Scilla — eleven years read complete

Annual indexes of the Scilla civil marriages read **entire** for **1874, 1876–1885** (eleven years),
plus **1875** — which has no index at all — scanned down its margins for acts 3–26. **No Donato
Michele among the grooms.** His eldest son was born 1878 and he was born c.1856, so the window is
closed at both ends.

What those years *do* hold is a settled Scilla Donato family: **Candeloro** → Romano Domenica (1874
act 62) and Bova Anna Maria (1877 act 43); **Carmela** → Tedesco Mariano (1875 act 26); **Bruno** →
Milano Concetta Caterina (1878 act 22); **Rocco** → Romano Concetta (1879 act 31); **Michelangelo**
→ Cannucci Francesca (1882 act 14).

→ **He is neither born at Scilla (1851, 1856, 1859 read complete) nor married there.** He came from
somewhere else, already married. **The one route left is his death act**, which names a birthplace
outright; the series runs to 1943.

Also noted in passing: *Costa Antonio × Migliorino Domenica*, act 30 of 1879 — Generosa Costa's
father was an Antonio Costa born c.1840, so a second marriage is possible but unproven; and
*Manganaro Carmelo × **Sofi** Giuseppa*, act 13 of 1883.

Index note: in these volumes the index sits on the **right-hand page**, the left being blank — so a
left-half crop returns nothing. Entries are grouped by initial letter and, within a letter, run in
**act order**.

## 14 September 2026 — Michele Donato, and the year nobody read

**The manifest broke it open.** The New Orleans list of the *Liguria*, March 1908, is a **two-page
form** and this archive had only ever read page one. The verso (frame 764, FamilySearch
`3:1:33SQ-G5CH-GM1`) carries **column 29, Place of Birth**. Against **line 15 — Michele Donato** the
clerk wrote **R. Calabria / Scilla**. Not a bulk copy of the residence column: lines 9–11 of the same
sheet say **Tresilico**, so the clerk was distinguishing between groups.

**Scilla, Nati 1855, atto 163.** 4 October 1855, 4 p.m., before **Antonino De Amico**, sindaco:
**DOMENICO DONATO, *figlio di CANDELORO*, di anni TRENTOTTO, MARINARO**, of Scilla, presented a male
child born to **NUNZIATA SOFI, di anni TRENTASETTE**, and to himself, on **3 October**, *nella casa di
propria abitazione*, and named him **MICHELE**. Witnesses Candeloro Benedetto, 31, *pastaro*; Rocco
Pizzarello, 32, *fabbro*.

→ **Three generations in one act**: Michele ← **Domenico Donato** (b. c.1817, *marinaro*) ←
**Candeloro Donato**.
→ **Ages exact at both ends**: 36 in July 1892 (act 162) and 52 in March 1908 (manifest). The tree's
1851 is **four years out**.
→ **His mother was a SOFI** — Nunziata Sofi — and he married **Maria Sofi**. Tied twice. And he named
his daughter **Nunziata** for his own mother, exactly as custom predicts for a first daughter.
→ The **Donato Candeloro** who marries at Scilla in 1874 and again in 1877 is very likely a grandson
named for the same Candeloro.

### Why it took a fortnight, and it was this archive's fault

The tree said 1851, so 1851 was read. The daughter's act said thirty-six, so 1856 was read, and 1859
for good measure. **The one year nobody read was 1855.** Three complete D sections, three honest
negatives, and the act was one volume to the left the whole time.

**The rule: a declared age is a range, and a range has to be read across, not sampled.** Three points
inside a window are not a search of the window.

**Calibration, Scilla Nati 1855** (container `LqAr1OG`, 129 images): Tavola at 123–127, alphabetical
by **surname**, with columns *Num. d'ordine | Nati | Patria | **both parents** | Giorno*. Acts: two to
an opening, `act = 115 + 2*(image − 60)`.

## 14 September 2026 — FindMyPast, while the trial lasts (2 days left)

**The lodger has a name and a wedding.** *United States Marriages*: **ROCCO ARLOTTA, 22, born 1878**,
married **ANTONIETTA TAVANI, 19**, in **Manhattan on 4 June 1900** — the same month the census
enumerated him at Rocco Arena's address. Father **ANTONIO ARLOTTA**, mother **NICOLINA CARATOZZOLA**;
her parents Giovanni Tavani and Peppina Fusto. (`FS/MAR/39104980/1`)

→ Closes the near miss: the Ellis arrival of 16 May 1898 aged 32 is **a third man**; the lodger's own
crossing is still unfound.
→ His father is **Antonio**, not the **Giovanni Arlotta** who was Serafina's father — **so he is not
her nephew.** A cousin is likelier and untested.
→ **He stayed**: a Rocco Arlotta baptises children at **Our Lady of Loretto** in 1905 and 1908.

**Our Lady of Loretto is a town in exile.** 84 Arena baptisms in the NY Roman Catholic index; at
Loretto alone the Arena fathers are **Rocco, Giovanni, Rosario, Michele, Felice, Pietro, Mariano,
Ignazio, Angelo, Vincenzo, Giacomo, Aurelio**. Rocco's own: **Antonio 1896, Serafina 1898, Clementina
1900/bapt 1901**. And two leads: **Angelica Arena** b./bapt 1900, father *Giovannie*; **Michela
Arena** b.1908, father *Giovanni*. Giovanni Arena landed May 1899 and was with Rocco in June 1900 —
if either child is his he did not go straight home. **Lead, not finding**: no mother in the index,
several Giovanni Arena in the register.

**The precise shape of the paywall.** The Catholic Heritage Archive is **Exclusive tier**, above this
trial: index rows free, **transcripts locked**. The transcripts carry the **mother's name and the
godparents** — and godparents in a southern Italian emigrant parish are almost always kin. That is
the single richest unopened seam for the American years, and it needs a full subscription, not more
searching.

**Negatives, each now confirmed by a second index.**
- Rocco Arena, **1910 US census** — absent.
- **Domenica Prostamo's 1951 voyage** — absent from *Australia, Inward, Outward & Coastal Passenger
  Lists*, which holds the same five Prostamo the NAA index does. And **no Mazza arrival 1949–53 at
  all** in that set, which reads as thin Queensland coverage rather than a missing person. Two
  indexes failing identically is a coverage problem, not a research one.
- **Australian Mazza sets do not reach this family.** Queensland parish burials hold an Angelo
  (1925–92) and a Helen (1885–1928); Sebastiano, who died in 2002, is not there. The Queensland Mazza
  of the electoral rolls and timber licences — Toowoomba and Drayton in the 1870s, Tully 1959 — are a
  different and older migration than this family's, which begins in 1949.

**Method:** FindMyPast's site search is URL-driven — `/search/results?datasetname=…&lastname=…` — and
the result rows scrape straight out of `tbody tr`. Transcripts are **client-rendered**: fetching the
URL returns only the SSR shell, so they must be navigated to.

### Domenico Donato × Nunziata Sofi — the marriage, four years in

The obvious next act after the 1855 birth: it would name **Candeloro Donato's wife** and **Nunziata
Sofi's parents**, two more couples on a direct line. Both were born c.1817–18, so the marriage is
most likely **1838–1848**.

**Read complete and negative: 1838, 1839, 1840, 1841, 1843.** Small years — 14, 26, 20, 19 marriages
— and the D section of each runs to two or three lines. **No Domenico Donato groom.**

**But 1843 gives something else.** Act 11: **DONATO ANTONIO** of Scilla, *«figlio di **BRUNO**»*,
marries **ANTONIA LANZA** of Catona, daughter of Antonio and Caterina Martello. A Donato whose father
is **Bruno** — and a **Donato Bruno** marries at Scilla in 1878. **There are at least two Donato
lines in this town**: the *Bruno* line and the *Candeloro* line Michele descends from. Telling them
apart will matter, and it explains why the Donato marriages of 1874–85 are so numerous while none of
them is his.

**Still to read: 1835–37 and 1842–1854.** Arks in `data/scilla-arks.tsv`. The Tavola sits in the last
three or four openings of each volume, alphabetical by the **groom's** surname, with *both* couples'
parents in the next column — so one image a year finishes it. Containers found so far: 1838
`5vEYjmr`, 1839 `wE6KNpW`, 1840 `LD6bJPO`, 1841 `w1rJg7O`, 1842 `Lpp8dGV`.

Also read in passing: **no Donato births at Scilla in 1840** (D section entries 42–53 complete),
which fits a couple not yet married.

**Scilla birth-Tavola containers added:** 1840 `5gGpk7y`, 1842 `58rKdQN`, 1844 `LNolOVK`, 1846
`5B6RYYo`, 1848 `wkd4Dee`.

**1847 also read and negative** — its D section is one line, De Marco Rocco.

**What remains is not all unread; some is unreadable.** 1835–37 and 1848–54 unopened. **1842 and
1844 were opened and are bad**: both carry *inchiostro sbiadito* and *tight binding* slips with the
D section in the gutter. They need the **acts** by margin scan, not the index.

**A trap in this archive's own ark list:** the 1845 and 1846 arks in `data/scilla-arks.tsv` lead to
**notificazioni** volumes, not the marriage acts. Scilla has two or three volumes a year in this
series and the list does not distinguish them — so a year can look read when the wrong book was
opened. Worth auditing the whole file before the next sweep.


## 14 September 2026 — the re-audit starts by catching me

**Clementina Arena's 1921 crossing: RETRACTED, and this archive has been wrong about it in both
directions in one day.**

The inherited FindMyPast record — *Clementina Arena, Ellis Island, 1921*,
`US/PASS/NY/ELLIS2/000191616/3` — rested on **a name and a year and nothing else**. It had never been
opened. Reading the neighbouring lines of the same manifest destroys it:

- **line 1: ROSA ARENA, 27, b.1894, residence VITTORIA (Ragusa, Sicily)**, ship *Giuseppe Verdi* ex
  Naples
- **line 2: GIOVANNI**, entered as **Rosa's father**
- **line 3: Clementina**, entered as **Rosa's sister**

Vittoria is four hundred kilometres from Scilla and at the far end of Sicily from Piedimonte Etneo.
**These are other people.**

So the sequence was: the page said *not found* (**right**); I "corrected" it this morning on the
strength of the unopened record (**wrong**); and it is now back to **not found** — two indexes, three
women called Clementina or Clemente Arena, none of them hers.

**The rule: a name and a year are not an identification.** The original entry survived for months
because it looked like a find rather than a guess. **A negative that has been tested is worth more
than a positive that has not** — and that is the whole premise of the re-audit.

### Also checked and negative, before it could become a claim

**Anna Arena, b.1893, married Giovanni la Perla in Manhattan on 4 September 1913** — her parents are
**Giuseppe Arena and Maria Ponetto**, *not* Rocco and Generosa. Not Rocco's daughter. Checked before
recording, which is the point.

### Accessible on the trial and worth knowing

**United States Naturalization Petitions** is open (transcript + image) and was never tried. It is
thin for Arena/Scilla — one Frances Arena, b.1905 — but it is the right set for the New York years
and should be swept properly by first name.

### FindMyPast, second pass — the relation columns

**Rocco Arena's four crossings, all four indexed with ship, port and a birth year of 1861:**

| year | ship | from | age | note |
|---|---|---|---|---|
| 1892 | **Elysia** | Naples | 31 | his first |
| 1894 | **Suevia** | Naples | 33 | **no longer "probable"** |
| 1900 | **Trave** | Genoa | 39 | **US Citizen, residence Scilla** |
| 1913 | **San Guglielmo** | Messina | 52 | US Citizen |

Four clerks over twenty-one years agreeing with a birth act none had seen. And the 1900 line says
what the archive did not know: **already naturalised, and living at Scilla** — three months before
the census finds him in Manhattan. He was travelling on a passport, not emigrating.

**The relation columns.** A manifest has two: who you left at the departure port, who you were going
to at the arrival port. This archive had never used them. 1913:

> **Departure port relation (WIFE): Corta Generosa**
> **Arrival port relation (NEPHEW): Antonio Arena**

Generosa stayed at Messina. Rocco sailed to a **nephew** — a son of Giovanni or Giuseppe Arena, and
the tree has no such person. **Lead, not finding**: his own son Antonio was seventeen and a clerk
could have written *nephew* for *son*.

**Corroborated:** Anna Arena, 1899, *Archimede* ex Napoli, age 6, b.1893, **residence Scilla** — a
second index agreeing with the Statue of Liberty record where the image shows her as *niece*.

**Negatives, each checked before it could become a claim:**
- «Gmi. Giovanni Antonio Arena», 41, b.1858, *Bolivia* 1899 — **residence Serra San Bruno**, going to
  a brother-in-law Pisano. **Not ours.** On name and year alone he would have looked like a match —
  the same trap as Clementina.
- **Giuseppe Arena of Scilla: no indexed crossing at all.** Of the three brothers, Giovanni and Rocco
  went to America; **Giuseppe appears to have stayed.**

**Technique to keep:** *a manifest line on its own is a name; a manifest line with its neighbours is a
household.* Reading the neighbours is what gave the 1913 nephew and what exposed the Clementina
error. Search URLs: `sourcecategory=travel+%26+migration` works where `datasetname=…passenger…`
returns nothing.

### The trial, third pass — naming custom does the proving

**Rocco Arlotta's children at Our Lady of Loretto: NICOLINA 1901, ANTONIO 1903, PEPPINA 1904.**
His marriage act gives his father **Antonio**, his mother **Nicolina Caratozzola**, his wife's mother
**Peppina Fusto**. First daughter ← paternal grandmother; first son ← paternal grandfather; second
daughter ← maternal grandmother. **Three for three**, from three free index rows — and it proves the
1900 lodger, the June 1900 bridegroom and the Loretto father are one man.

Two more Arlotta households in the same register: **Francesco** (six children 1901–11) and
**Giovanni** (Maria Carmela 1896).

**Two absences that argue.**
- **Rocco Arena has no naturalisation petition in this collection**, though entered as *US Citizen* on
  the manifests of 1900 *and* 1913. The set begins too late; his declaration is in an earlier New York
  court series — NARA New York, not a subscription site.
- **Antonio Arena, b. Manhattan 4 October 1896, is not in the New York WWI draft registrations.** He
  was a citizen and should have been. With Rocco absent from the 1910 census and sailing *without*
  Generosa in 1913, it reads one way: **the family had gone back to Italy and taken the children.**
  The boy born in Manhattan was at Scilla when his own country called him up.

**Where the trial stops paying.** Arena and Arlotta are too common in New York to identify from index
rows alone, and what would separate them — the **mother's name and the godparents** in the parish
transcripts — is the Exclusive tier. Beyond that, the remaining American work needs NARA, not FindMyPast.

## 14 September 2026 — the audit of negatives, and two places that were three

### Every negative in this archive, re-read for what set its window

**Nine negatives audited; five had already failed.** Not because the reading was careless — each was
a complete alphabetical section, bounded above and below — but because **the window was set by
something soft and the search then honoured it exactly**.

| sought | window | set by | out by |
|---|---|---|---|
| Giovanni Arena's birth | 1857–60 | a declared age (33 in 1892) | **4 years** |
| Michele Donato's birth | 1851, 1856, 1859 | a tree date + a declared age | **1 year** |
| Francesco Antonio × Serafina's marriage | 1858–59 | an assumed eldest child (Giuseppe 1860) | **7–9 years** |
| Rocco × Generosa's marriage | 1885–94 | a census duration ("married ten years") | the one unread year |
| Serafina Arlotta's birth | 1833 | a declared age (28 in 1861) | **3 years** |

**The rule: a window derived from a declared age or an assumed first child must be widened by at
least five years in both directions before a negative inside it means anything.** Ages in this
archive run one to four years out as a matter of routine, in either direction; and "eldest child"
has twice meant "eldest child found so far".

**Four still stand and are the same shape** — Rocco Arena *di Orazio* (1856, one year, and the
parentage it tested is now overturned anyway); Filippo Arena × Domenica Costa (1818–19, two years, on
an assumed eldest child); **Giovanni Arlotta × Maria Costa (1829, ONE year** — the weakest in the
archive, and he was born c.1779, so any civil-era marriage would be a *second* one); Giuseppi
Polistena (1875, one year). Published at `/audit`, linked from `/method`.

### Two places that were three, and a dot in the wrong province

The export spelt Scilla three ways — **Scillla** (three l's), bare **Scilla**, and **Scilla, Reggio
Calabria** — so the atlas drew one dot and left two empty places beside it; and **Sorianno Calabro**
has two n's. Normalised in `tools/build_more.py` from `data/place-spellings.tsv`, listed openly on
`/places`, export untouched.

**Soriano Calabro then needed a coordinate.** It is not in the estate gazetteer, and
"Soriano Calabro, Italy" resolves to **42.638, 12.674 — Soriano nel Cimino in Lazio**, four hundred
kilometres north. The real comune is at **38.5969, 16.2304** (verified against OSM Nominatim, comune
boundary, postcode 89831) and is recorded in a new `data/gazetteer-local.json`, overlaid by
`tools/atlas.py` — **the shared kit untouched**.

**Atlas: 62 placed, 0 unplaced, 354 people** — up from 61 placed with 2 unplaced.

## 14 September 2026 — Briatico: the fourth quarter opened

**It was never blocked, only unlooked-at.** The Prostamo descent is eight generations deep in the
tree and documented in **one** of them. The Archivio di Stato di Catanzaro has **555 volumes for
Briatico** on Antenati, with **Potenzoni** catalogued separately.

**Civil registration in Calabria begins in 1809**, under the French — seven years before Scilla — and
Briatico's Napoleonic *Nati*, *Matrimoni* and *Morti* all survive from that year. **Generations 4 and
5 are inside the civil era**: Antonino Prostamo (c.1785) and Domenico (c.1820).

**Two ark formulas, both verified:**
- **Nati** restaurazione: `ark(Y) = an_ua87718 + (Y − 1816)`
- **Matrimoni** restaurazione: `ark(Y) = an_ua87654 + (Y − 1840)`

Full map in `data/briatico-arks.tsv`. Series: Nati 86 vols, Matrimoni 88, Morti 91, **Matrimoni
processetti 72** (the spouses' own birth certificates, filed with the marriage — untouched).

**A gap that explains something.** Marriages run **1840–1858 and then stop until 1911**. Alfonso
Prostamo married Caterina Melluso on **21 May 1887**, squarely inside it — which is why that act
comes to this archive from FamilySearch and not Antenati.

**First read: Briatico, Nati 1820 — the tree's year for Domenico Prostamo — NEGATIVE.**
Twenty-seven births in the whole year. The Tavola is **alphabetised by the child's GIVEN name**, the
same trap as Scilla 1818. Under **D** the year holds one Domenico: **Insanni Domenico, *figlio
naturale*, 27 May**. Not a Prostamo.

So the tree's 1820 is now a *tested* negative rather than an untested assertion — and by this
archive's own audit rule, an undocumented tree date must be widened five years each way before that
negative means anything. **1818, 1819, 1821, 1822 are fetched and unread**; the run 1816–1830 costs
about one image a year.

**Shape of the registers here:** a small comune — 27 births a year, and *one* marriage in the whole
of 1850, four in 1851, four in 1852, three in 1854. Whole years can be read at a glance, which makes
this quarter cheap to sweep once started.

## 26 November 2026 — Giovanna Romano's sisters, and their husbands, written down for their name pages

Nothing new was searched. This copies here what the search row of 20 September 2026 (the six Scilla surnames written out in full)
and the correction "Missing people — GIOVANNA ROMANO'S SISTERS" already record from the Antenati name index for Scilla, deaths:

- **Maria Romano**, died 1917, daughter of Annunziato Romano and Angela Zirilli, wife of **Giovanni Cardona**.
- **Concetta Romano**, died 1926, same parents, wife of Rocco Donato (she already has a name page).
- **Mariantonia Romano**, died 1930, same parents, wife of **Matteo Bova**.

Those rows record the name index; they do not record that the three death acts were opened.


## 29 November 2026: Bonaccorso is Bonanno

There is no second Rosario Mazza married to a second Leonarda. Leonarda Bonanno is also written Bonaccorso or Buonaccorso (parish burial 1872, birth 1877, civil marriage 1905, banns 1926; the 1905 church entry writes Bonanno). Earlier passages here that separate the two households are withdrawn.
