# Arbeitsanweisungen für Claude

Diese Datei gilt für jede Claude-Sitzung in diesem Repository. Sie ergänzt
[KONVENTIONEN.md](KONVENTIONEN.md) (Aufbau, Notation, Makros) und hat bei
Widersprüchen Vorrang. Beide Dateien vor der ersten Änderung lesen.

## Worum es geht

Skript zur ETH-Vorlesung *Physik I – Klassische Mechanik und Thermodynamik*
(Prof. Dr. Daniela Rupp, Studiengänge Physik, Mathematik, Interdisziplinäre
Naturwissenschaften). Quelle sind die handschriftlichen Vorlesungsmitschriften
und Folien der Dozentin sowie die Unterlagen des Mathematik-Crashkurses. Daraus
entsteht ein formelles Lehrbuch im ETH-Stil: thematisch geordnet (nicht nach
Vorlesungsterminen), mit rotem Faden, Wiederholungen zusammengeführt statt
dupliziert.

Das Repository ist **öffentlich**. Jeder Push auf `main` baut das PDF, pflegt
das Release `stand-vlNN` und kopiert das PDF samt Kapitel-PDFs auf die
Begleitseite https://physik1.github.io (separates Repository
`physik1/physik1.github.io`).

## Arbeitsablauf

1. Vor jeder Änderung den neusten Stand holen: `git fetch origin main` und
   `git merge --no-edit origin/main` (andere Sitzungen pushen parallel).
2. Änderungen **direkt auf `main`** committen und pushen, ohne Pull Request,
   sofern die Auftraggeberin oder der Auftraggeber nichts anderes sagt. Wird ein
   Push abgelehnt, erneut holen, mergen, pushen; nie force-pushen.
3. Commit-Autor ist das GitHub-Konto der Person, die den Auftrag gibt
   (Noreply-Adresse von GitHub). Commit-Nachrichten auf Deutsch, inhaltlich
   beschreibend («Vorlesung 12 eingearbeitet: …»), ohne angehängte
   `Co-Authored-By`- oder Sitzungszeilen.
4. Vor dem Push lokal kompilieren (`latexmk -pdf main.tex`, TeX Live;
   in der Cloud bei Bedarf `apt-get install texlive-full latexmk` oder die
   benötigten Pakete). Das Skript kompiliert **ohne Warnungen**; neue
   Warnungen beheben. Danach das fertige PDF als `Physik1_Skript_HS26.pdf` im
   Root ersetzen und mitcommitten.
5. Nach Layout- oder Abbildungsänderungen das PDF **Seite für Seite visuell
   prüfen** (Seiten als Bilder rendern, Montagen ansehen): Überlappungen,
   leere Boxfragmente, halbleere Seiten, abgeschnittene Formeln.
6. Mitschriften, Folien, Übungsserien und die offizielle Formelsammlung
   **nie ins Repository legen** (öffentlich, Urheberrecht der Dozentin).
   Auch keine Personennamen aus Folien übernehmen (Assistierende,
   Rekordhalter, Preisträger); historische Namen wie Galilei oder Newton sind
   in Ordnung.
7. Dateien in `praeambel/` nur gezielt ändern: bestehende Blöcke nicht
   entfernen, umordnen oder «aufräumen».

## Neue Vorlesung einarbeiten (Checkliste)

- Stoff dem passenden Kapitel/Abschnitt zuordnen (neues Thema → neues File
  `kapitel/NN_<thema>.tex`, in `main.tex` einbinden). Wiederholungen nicht
  doppelt aufnehmen, Nachträge an der systematisch richtigen Stelle.
- Handschrift vor Folien bei Formeln. Jede Formel selbst nachrechnen
  (Dimension, Vorzeichen, Grenzfälle); im Skript steht immer die physikalisch
  korrekte Form. Abweichungen werden nicht kommentiert.
- `anhang/b_vorlesungsuebersicht.tex` ergänzen, `\date{Stand: Vorlesung NN
  (TT.MM.JJJJ)}` in `main.tex` nachführen (steuert das Release), Stand-Badge
  und «Vorlesungen 1 bis NN» im README nachführen.
- Neue Symbole ins Symbolverzeichnis `anhang/notationsverzeichnis.tex`
  (`\sym{Symbol}{Bedeutung}{Einheit}{Label}`), Abweichungen von der
  offiziellen Formelsammlung in Anhang C, neue Mathematik (Crashkurs) in
  Anhang A, Begriffe mit `\index{…}`.
- Kapitelende nachführen: `\rueckblick`, `formeluebersicht` (Zeilen
  `\fu{Name}{Formel}{Gültigkeit}{label}`), `\verstaendnisfragen` mit
  `\frage{kX-n}{…}` und ausführlicher, begründeter Lösung `\loesung{kX-n}` in
  `anhang/d_loesungen.tex`.
- Demonstrationsexperimente nur kurz mit `\experiment{…}`; Clicker-Fragen und
  Anekdoten nicht aufnehmen.

## Stil und Didaktik

- Deutsch, **Schweizer Rechtschreibung** (kein ß), Anführungszeichen «…» bzw.
  `\enquote{…}`.
- Ziel: Verständnis statt Auswendiglernen, auf ETH-Niveau. Erklärungen stehen
  im Fliesstext und sind physikalisch-mathematisch: Prinzipien und Symmetrien,
  Struktur der Gleichungen, Dimensionsanalyse, Grenzfälle, Gültigkeitsbereich,
  präzise Deutung jedes Terms, Querverweise. **Keine Alltagsanalogien,
  Metaphern oder «anschaulich»-Floskeln.**
- Lehrbuchaufbau: jeder Abschnitt beginnt mit der physikalischen Frage bzw.
  dem Problem, dann die Definition; explizite Überleitungen zwischen
  Abschnitten; vor jeder Rechnung das Ziel nennen, danach das Ergebnis deuten.
- Herleitungen mit allen Zwischenschritten: bei jedem Schritt sagen, was
  eingesetzt, abgeleitet, gekürzt oder welche Identität benutzt wird.
- Gliederung statt Textblöcke: kurze Absätze, wichtige Formeln abgesetzt
  (nicht viele Inline-Formeln in einem Absatz), `\paragraph`-Zwischentitel,
  Aufzählungen, in Beispielen und Herleitungen `\schritt{Gesucht}`,
  `\schritt{Idee}`, `\schritt{Kontrolle}` usw.
- Allgemeines Gesetz zuerst, Spezialfall als Beispiel.
- **Keine Achtung-/Fehler-/Warnkästen** (bewusst entfernt, nicht wieder
  einführen).
- Kernresultate mit `\zentral{…}` bzw. `kernformel`; Definitionen, Sätze und
  Beispiele in den vorhandenen Umgebungen (`praeambel/umgebungen.tex`).

## Layout (nicht ändern ohne Auftrag)

- Zeilenabstand 1,5; Überschriften und Kapitelnummern schwarz; Kopf- und
  Fusslinie schwarz 0,6 pt; Ränder gemäss `geometry` in `praeambel/pakete.tex`.
- Formelabstände: global über `\formelabstaende` (15 pt, kurz 12 pt), in
  Kästen 11 pt; in `kernformel`-Boxen alle vier Display-Skips (auch die
  «short»-Varianten) explizit 3 pt, sonst entsteht Leerraum in der Box.
- Boxen dürfen umbrechen; gegen leere Tabellenköpfe bzw. Boxfragmente
  `\Needspace*` oder gezielt `\pagebreak` verwenden.
- Titelseite nennt die Vorlesung von Prof. Dr. Daniela Rupp; keine
  Verfassernamen im Klartext. Das Vorwort dankt Prof. Rupp.

## Abbildungen

- Viele Abbildungen, nach den Skizzen der Mitschriften, Farbe erwünscht.
  Funktionsgraphen in `grafiken/plots.py` (matplotlib, `physikachsen(...)`,
  Endgrösse), Skizzen mit der Bibliothek `grafiken/abb` in `grafiken/kapN.py`
  (`@abbildung("<name>")`, erzeugen mit `python3 grafiken/figuren.py <name>`).
  Die erzeugten PDFs werden mitcommittet (Overleaf/Workflow brauchen kein
  Python). `abbildungen/<name>.tex` enthält nur `\includegraphics`, eingebunden
  in einer `figure` (nie in einem Kasten), Label `fig:<name>`.
- Stil: flacher Vektorstil, keine gerenderten 3D-Körper; Personen nur mit der
  Piktogramm-Figur `abb.figur.figur(...)`. Geometrie berechnen, nicht von Hand
  setzen. Nur das Flussdiagramm `aufbau` ist TikZ.
- Farbcode: Ort blau, Geschwindigkeit grün, Beschleunigung orange, Kraft rot,
  Drehgrössen violett, Energie türkis, Hilfslinien grau. Thermodynamik:
  Isotherme blau, Isochore grün, Isobare orange, Adiabate rot; bei
  Carnot/Stirling Isotherme bei T_h rot, bei T_k blau. Gleiche Grösse = gleiches
  Symbol und gleiche Farbe in allen Abbildungen.
- Bezeichnungen: Federkonstante `D`, Gleitreibungskraft `F_Gl`, Gewicht `F_G`,
  äussere Kraft `F_äussere` (`F_ext` nur für den Antrieb in Kap. 6),
  kinetische Energie in Kap. 6 `E_kin` (dort ist `T` die Periode).
- Physik korrekt: Kräfte am realen Angriffspunkt, Kraftpaare auf derselben
  Wirkungslinie, Vektoradditionen als Dreieck oder sauberes Parallelogramm,
  Längen konsistent, Zahlen nachrechnen.
- Beschriftungen mit sichtbarem, gleichmässigem Abstand zu Linien, Pfeilen,
  Kanten und Nachbarteilbildern; Labels bleiben am Objekt (keine automatische
  Verschiebung), notfalls dünne Führungslinie. Nichts abschneiden.
- Jede neue oder geänderte Abbildung einzeln bei ≥ 200 dpi ansehen und mit
  der Skizze der Mitschrift vergleichen (Pfeilrichtungen, fehlende Elemente),
  danach nochmals im fertigen PDF.

## Was nicht ins Repository gehört

- Mitschriften, Folien, Übungsserien, offizielle Formelsammlung (siehe oben).
- Private Notizen, Zugangsdaten, Tokens.
- Hinweise auf Fehler in den Quellen; das Skript enthält einfach die korrekte
  Fassung.
