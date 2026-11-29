#!/usr/bin/env python3
"""The rows /snapshots/ takes from picture data this archive already keeps.

    python3 tools/snapshot_rows.py            write sources/snapshots.extra.json
    python3 tools/snapshot_rows.py --check    fail if that file is stale

then the kit's builder (tools in the pinned kit) turns it, with sources/snapshots.psv,
into site/src/data/snapshots.json:

    python3 site/node_modules/@daviddef/archive-kit/kit/tools/snapshots.py --root .

WHAT GOES IN. A picture of a record page, or of one entry on it, that this archive
already publishes under site/public/plates/. No image is added or copied.

  1. every plate declared in data/register-reads.tsv (title, text and citation are
     that row's own), where the record is dated 1925 or earlier;
  2. the register plates a page draws without a row in that file, listed below, with
     the caption, citation and viewer address the archive already gives them.

WHAT STAYS OUT.

  - every file in data/photo-manifest.json: portraits and family photographs from the
    family tree export, and the ones held but not drawn (a stock graphic and copies).
    None is a record page.
  - a declared plate dated after 1925, or with no year, until somebody has opened the
    image, found that it names nobody living, and added it to LOOKED below.
  - site/public/flags/, hero/, og.png and the favicon: drawn graphics and a view.

No row names a person it supports (`slugs` is blank): this archive's data does not tie
a plate to a person page, and a matching name is not a tie.
"""
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "sources/snapshots.extra.json"
PLATES = "site/public/plates"
ANTENATI = "https://antenati.cultura.gov.it/ark:/12657/"
CATANIA = "Archivio di Stato di Catania"
REGGIO = "Archivio di Stato di Reggio Calabria"
LAST_YEAR_UNOPENED = 1925
# Plates dated later than that, or undated, that have been opened and name nobody living.
LOOKED = set()

# Parts of a citation that say WHERE in the book, not which book.
WHERE = re.compile(r"^(atto |no\. |p\. |annual index|Indice [Aa]nnuale|Tavola annuale|entry |fascicolo )")

# Citations whose picture sits in a different volume from the record it copies: the book is the
# volume photographed (the one the citation's Antenati ark and image number belong to).
FILED_IN = {
    "scilla-processetti1844-n20-donato-nascita.jpg":
        ("Scilla, Matrimoni processetti 1842-1845", "Nati 1816, atto 207, as copied into the marriage bundle"),
    "scilla-processetti1844-n20-sofi-nascita.jpg":
        ("Scilla, Matrimoni processetti 1842-1845", "Nati 1817, atto 129, as copied into the marriage bundle"),
    "pizzo-colerici1837-atto327.jpg":
        ("Briatico, Matrimoni processetti 1849-1854",
         "certified extract of 20 May 1849 from Pizzo, morti colerici 1837, atto 327"),
    "zambrone-morti1815-atto40.jpg":
        ("Briatico, Matrimoni processetti 1849-1854",
         "certified extract of 26 May 1849 from Zambrone, Morti 1815, atto 40"),
}

# Piedimonte Etneo plates drawn from site/src/data/sicilian-acts.json (its caption is `says`);
# the act's volume and image come from data/pe-mazza-acts.tsv.
# plate: (year, act, title, book if not the ordinary volume, image text if the page gives more)
PIEDIMONTE = {
    "act3-salvatore-mazza.jpg": ("1873", "3", "The birth of Salvatore Mazza, 1873", "", "images 3–4"),
    "act34-nicotra-maria-1875.jpg": ("1875", "34", "The birth of Maria Nicotra, 1875", "", ""),
    "matr1874-act26-mazza-raiti.jpg": ("1874", "26", "Antonino Mazza marries Rosa Raiti, 1874", "", ""),
    "matr1876-act5-mazza-sciacca.jpg": ("1876", "5", "Salvatore Mazza marries Concetta Sciacca, 1876", "", ""),
    "matr1876-act5-father-detail.jpg": ("1876", "5", "Detail of act 5 of 1876", "", ""),
    "act164-mazza-antonino.jpg": ("1877", "164", "The birth of Antonino Mazza, 1877", "", ""),
    "act168-mazza-orazio.jpg": ("1877", "168", "The birth of Orazio Mazza, 1877", "", ""),
    "act168-rosario-lower.jpg": ("1877", "168", "The birth of Orazio Mazza, 1877: the act continued", "", ""),
    "act205-mazza-venerio.jpg": ("1879", "205", "The birth of Venerio Mazza, 1879", "Nati 1879, supplementary volume", ""),
    "act66-mazza-gaetano.jpg": ("1880", "66", "The birth of Gaetano Mazza, 1880", "", ""),
}

# Scilla birth acts drawn on /scilla/: the reading is data/scilla-reads.tsv, the image number the page's.
# plate: (year, act, ark, image)
SCILLA = {
    "scilla-act228-arena-rocco.jpg": ("1861", "228", "an_ua2002933", "117"),
    "scilla-act81-arena-1870.jpg": ("1870", "81", "an_ua16601232", "19"),
    "scilla-act206-polistena-giovanni.jpg": ("1883", "206", "an_ua16601246", "73"),
    "scilla-act162-donato-annunziata-1892.jpg": ("1892", "162", "an_ua16601257", "56"),
    "scilla-act230-arena-giuseppe-1892.jpg": ("1892", "230", "an_ua16601257", "79"),
    "scilla-act22-arena-anna-1893.jpg": ("1893", "22", "an_ua16601258", "9"),
}

# Plates whose only caption is on the page that draws them: the title is that image's alt text,
# `says` is from its caption, word for word.
# plate: (title, book, archive, place in the book, ark, says)
ON_THE_PAGE = {
    "giarre1820-nati-nicotra.jpg": (
        "Giarre, Nati 1820 — the N section, with two Nicotra households",
        "Giarre, Nati 1820", CATANIA, "annual Tavola, N section", "an_ua68978", "553",
        "**198 · Nicotra Rosaria** — Nicotra Simone / Dadone Marianna, 13 April. **228 · Nicotra Carmela** — "
        "**Nicotra Rosario** / Providenza Rosa, 1 May. Below them Nucifora, Nicolosi and Nota, and then O. "
        "No *Don* and no *Donna* on the page."),
    "giarre1844-matr54-don-alfio.jpg": (
        "Giarre, Matrimoni 1844, atto 54 — Nicotra D.r D. Alfio",
        "Giarre, Matrimoni 1844", CATANIA, "annual Tavola, atto 54", "an_ua68872", "162",
        "«**Nicotra D.r D. Alfio** — *Giarre* — **Nicotra D. Giuseppe / Caltabiano D. Gioachina**» marrying "
        "«Consoli D. Antonina — Consoli D. Biaggio…», 19 August. Those two parents are the same pair Riposto "
        "wrote for its Don Alfio six years earlier, which is what joins the two acts into one man."),
    "mascali1847-sections-out-of-order.jpg": (
        "Mascali, Matrimoni 1847 — the Tavola's sections run C, then N, then M",
        "Mascali, Matrimoni 1847", CATANIA, "annual Tavola", "an_ua70173", "23",
        "Read down the headings: **C** (Currnaci, Costa), then **N** (Neri Leonardo, atto 8), then **M** "
        "(Maccarrone). **The N sits before the M.** This is the page that cost nine Mascali birth years their "
        "certainty — a reading that clears a year by checking M into the next letter cannot work here."),
    "mascali1875-act144-maria-nicotra.jpg": (
        "Mascali, Nati 1875, atto 144 — the birth of Maria Nicotra",
        "Mascali, Nati 1875", CATANIA, "atto 144, right-hand page", "an_ua81754", "68",
        "«È comparso **Giovanni Nicotra**, di anni *ventotto*, *lavorante*, domiciliato in Mascali… alle ore "
        "*pomeridiane nove e minuti trenta*, del dì *otto* del corrente mese, nella casa posta in *contrada "
        "Sopra Pietrafitta*… da **Venera Cassaniti** di lui moglie… a cui dà il nome di **Maria**.» The "
        "witnesses are Gaetano Cardillo and Salvatore Leo, both thirty, both *lavoranti*, and neither could write."),
    "riposto1844-matr39-nicotra-giarre.jpg": (
        "Riposto, Matrimoni 1844, atto 39 — Nicotra Salvadore, patria Giarre",
        "Riposto, Matrimoni 1844", CATANIA, "annual Tavola, atto 39", "an_ua73136", "96",
        "Six columns: the spouses, **the patria of each**, all four parents, and the date. **Nicotra Salvadore "
        "— Giarre — Nicotra Alfio / Pappalardo Rosa**, marrying **Barbagallo Maria — Riposto — Barbagallo "
        "Rosario / Campagna Anna**, in July 1844. The day of the month is not legible in the index; the act "
        "itself would give it."),
}


def path(rel):
    return os.path.join(ROOT, rel)


def tsv(rel):
    with open(path(rel), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def load(rel):
    with open(path(rel), encoding="utf-8") as f:
        return json.load(f)


def split_cite(plate, cite):
    """(book, place in the book, Antenati reference) from a register-reads citation."""
    segments = cite.split(" — ")
    head, last = segments[0], segments[-1]
    m = re.match(r"^(.*?)(?:\s*\(Antenati (.*)\))?$", last)
    archive, ref = m.group(1), m.group(2) or ""
    parts = [p for p in head.split(", ") if not p.startswith("Stato civile")]
    if plate in FILED_IN:
        book, where = FILED_IN[plate]
    else:
        book = ", ".join(p for p in parts if not WHERE.match(p))
        where = ", ".join(p for p in parts if WHERE.match(p))
    return "%s — %s" % (book, archive), where, ref


def row(plate, title, film, where, says, ark, arks):
    return {"id": os.path.splitext(plate)[0].lower(), "entry": "", "page": "plates/" + plate, "title": title,
            "film": film, "where": where, "view": ANTENATI + ark if ark in arks else "", "says": says,
            "slugs": [], "captured": "", "note": ""}


def build():
    """(rows, notes, problems)."""
    notes, problems, rows = [], [], []
    arks = load("site/src/data/records.json")["ark"]
    photos = {r["file"] for r in load("data/photo-manifest.json")}
    declared = set()

    for r in tsv("data/register-reads.tsv"):
        plate = r["plate"]
        declared.add(plate)
        film, where, ref = split_cite(plate, r["cite"])
        years = re.findall(r"\b1[5-9]\d\d\b|\b20\d\d\b", r["cite"])
        if (not years or max(map(int, years)) > LAST_YEAR_UNOPENED) and plate not in LOOKED:
            notes.append("held back until opened and checked (late or undated): %s" % plate)
            continue
        ark = re.search(r"an_ua\d+", ref)
        place = " · ".join(x for x in (where, "Antenati " + ref if ref else "") if x)
        rows.append(row(plate, r["title"], film, place, r["what"], ark.group(0) if ark else "", arks))

    # a plate that has since been given a row in register-reads.tsv is taken from there
    captions = {p["f"]: p["t"] for p in load("site/src/data/sicilian-acts.json")["plates"]}
    acts = {}
    for a in tsv("data/pe-mazza-acts.tsv"):
        acts.setdefault((a["year"], a["act"]), a)
    for plate, (year, act, title, book, images) in PIEDIMONTE.items():
        if plate in declared:
            continue
        a = acts.get((year, act))
        if a is None or plate not in captions:
            problems.append("%s: its act or caption is no longer in the data" % plate)
            continue
        series = book or "%s %s" % ("Matrimoni" if a["kind"] == "marriage" else "Nati", year)
        place = "atto %s · Antenati %s, %s" % (act, a["ark"], images or "img " + a["img"])
        rows.append(row(plate, title, "Piedimonte Etneo, %s — %s" % (series, CATANIA), place,
                        captions[plate], a["ark"], arks))

    reads = {}
    for a in tsv("data/scilla-reads.tsv"):
        reads.setdefault((a["year"], a["act"]), a)
    for plate, (year, act, ark, image) in SCILLA.items():
        if plate in declared:
            continue
        a = reads.get((year, act))
        if a is None:
            problems.append("%s: its act is no longer in data/scilla-reads.tsv" % plate)
            continue
        says = "Father: %s. Mother: %s." % (a["father"].rstrip("."), a["mother"].rstrip("."))
        rows.append(row(plate, a["name"], "Scilla, Nati %s — %s" % (year, REGGIO),
                        "atto %s · Antenati %s, image %s" % (act, ark, image), says, ark, arks))

    for plate, (title, book, archive, where, ark, image, says) in ON_THE_PAGE.items():
        if plate in declared:
            continue
        rows.append(row(plate, title, "%s — %s" % (book, archive),
                        "%s · Antenati %s, image %s" % (where, ark, image), says, ark, arks))

    # sort by book, then by the image or act number, so a volume reads in its own order
    def order(r):
        return (r["film"], [int(n) if n.isdigit() else 0 for n in re.findall(r"\d+", r["where"].split(" · ")[0])], r["id"])
    rows.sort(key=order)

    # not a failure: tools/check_plates.py owns "every plate is accounted for"
    taken = {r["page"].split("/", 1)[1] for r in rows}
    psv = path("sources/snapshots.psv")
    by_hand = open(psv, encoding="utf-8").read() if os.path.exists(psv) else ""
    for f in sorted(os.listdir(path(PLATES))):
        if not f.startswith(".") and f not in taken and f not in photos and "plates/" + f not in by_hand:
            notes.append("not on /snapshots/ (give it a row in data/register-reads.tsv or sources/snapshots.psv): %s" % f)
    for f in sorted(taken & photos):
        problems.append("%s: a family photograph cannot also be a record page" % f)
    return rows, notes, problems


def main():
    rows, notes, problems = build()
    print("snapshot rows from the archive's own data: %d" % len(rows))
    for n in notes:
        print("  note", n)
    for p in problems:
        print("  FAIL", p)
    if problems:
        return 1
    text = json.dumps(rows, ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv[1:]:
        have = open(path(OUT), encoding="utf-8").read() if os.path.exists(path(OUT)) else None
        if have != text:
            print("  FAIL %s is %s: run python3 tools/snapshot_rows.py, then the kit's tools/snapshots.py, and commit both"
                  % (OUT, "missing" if have is None else "stale"))
            return 1
        return 0
    with open(path(OUT), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
