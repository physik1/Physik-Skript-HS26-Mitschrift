"""Teilt das kompilierte Skript in einzelne Kapitel-PDFs (für die Website).

Aufruf: python3 werkzeuge/kapitel_pdf.py Physik1_Skript_HS26.pdf ZIELORDNER

Grundlage sind die PDF-Lesezeichen (hyperref): Das Inhaltsverzeichnis, jedes
Kapitel 1, 2, … (kapitel-1.pdf) und jeder Anhang A, B, … (anhang-a.pdf) werden
als eigene Datei gespeichert. An jedes Kapitel werden die Lösungen seiner
Verständnisfragen aus Anhang D angehängt (Abschnitt D.n).
Zusätzlich entsteht ZIELORDNER/kapitel.json mit Art (inhalt, kapitel, anhang),
Nummer, Titel, Datei, Seiten und Grösse für die Download-Liste der Website.
"""
import json
import logging
import re
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter

logging.getLogger("pypdf").setLevel(logging.ERROR)  # Hinweise zu wegfallenden Querverweisen

quelle, ziel = Path(sys.argv[1]), Path(sys.argv[2])
ziel.mkdir(parents=True, exist_ok=True)
r = PdfReader(quelle)
n_seiten = len(r.pages)

# Oberste Lesezeichen mit Startseite (0-basiert) und ihren Unterlesezeichen
oben = []
for x in r.outline:
    if isinstance(x, list):
        if oben:
            oben[-1]["unter"] = [(r.get_destination_page_number(y), y.title) for y in x if not isinstance(y, list)]
    else:
        oben.append({"titel": x.title, "seite": r.get_destination_page_number(x), "unter": []})
for i, k in enumerate(oben):
    k["ende"] = (oben[i + 1]["seite"] if i + 1 < len(oben) else n_seiten) - 1

# Lösungen der Verständnisfragen je Kapitel (Anhang D, Abschnitte D.n)
loesungen = {}
anhang_d = next((k for k in oben if re.match(r"D\s", k["titel"])), None)
if anhang_d:
    u = anhang_d["unter"]
    for j, (s, t) in enumerate(u):
        m = re.match(r"D\.(\d+)\s", t)
        if not m:
            continue
        # bis und mit der Seite, auf der der nächste Abschnitt beginnt (Abschnitte teilen sich Seiten)
        e = u[j + 1][0] if j + 1 < len(u) else anhang_d["ende"]
        loesungen[m.group(1)] = (s, max(s, e))

eintraege = []


def speichern(w, art, nr, titel, datei, seiten):
    """Schreibt eine Teil-Datei und nimmt sie in die Liste für kapitel.json auf."""
    with open(ziel / datei, "wb") as f:
        w.write(f)
    eintraege.append({"art": art, "nr": nr, "titel": titel, "datei": datei, "seiten": seiten,
                      "mb": round((ziel / datei).stat().st_size / 1e6, 1)})


# Inhaltsverzeichnis: hat kein Lesezeichen, steht zwischen Vorwort und Kapitel 1
kap1 = next(k["seite"] for k in oben if re.match(r"1\s", k["titel"]))
inhalt = next((s for s in range(kap1)
               if re.search(r"^\s*Inhaltsverzeichnis\s*$", r.pages[s].extract_text(), re.M)), None)
if inhalt is None:
    sys.exit("Inhaltsverzeichnis vor Kapitel 1 nicht gefunden")
w = PdfWriter()
w.append(r, pages=(inhalt, kap1), import_outline=False)
w.add_outline_item("Inhaltsverzeichnis", 0)
w.add_metadata({"/Title": "Physik I – Inhaltsverzeichnis"})
speichern(w, "inhalt", "", "Inhaltsverzeichnis", "inhaltsverzeichnis.pdf", kap1 - inhalt)

for k in oben:
    m = re.match(r"(\d+|[A-Z])\s+(.+)", k["titel"])
    if not m:
        continue
    nr, titel = m.groups()
    art = "kapitel" if nr.isdigit() else "anhang"
    w = PdfWriter()
    w.append(r, pages=(k["seite"], k["ende"] + 1), import_outline=False)
    teil = w.add_outline_item(k["titel"], 0)
    for s, t in k["unter"]:
        w.add_outline_item(t, s - k["seite"], parent=teil)
    seiten = k["ende"] - k["seite"] + 1
    if nr in loesungen:
        a, e = loesungen[nr]
        w.append(r, pages=(a, e + 1), import_outline=False)
        w.add_outline_item("Lösungen der Verständnisfragen", seiten)
        seiten += e - a + 1
    w.add_metadata({"/Title": f"Physik I – {art.capitalize()} {nr}: {titel}"})
    speichern(w, art, nr, titel, f"{art}-{nr.lower()}.pdf", seiten)

json.dump(eintraege, open(ziel / "kapitel.json", "w"), ensure_ascii=False, indent=1)
print("\n".join(f"{e['nr']:>2}  {e['titel']:<40} {e['seiten']:>3} S.  {e['mb']} MB" for e in eintraege))
