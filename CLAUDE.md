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

## Lizenz

- Inhalt (Text, Abbildungen, PDF; auch die Texte der Begleitseite):
  CC BY-NC-SA 4.0, Volltext in `LICENSE`. Quellcode (`praeambel/`,
  `grafiken/`, `werkzeuge/`, `.github/`; Website-Code): MIT, `LICENSE-CODE`.
- Rechteinhaberin: «Prof. Dr. Daniela Rupp und Mitwirkende». Lizenzhinweis
  auf der Seite nach der Titelseite (`main.tex`), im README (Abschnitt
  «Lizenz»), in CONTRIBUTING und in der Fusszeile der Begleitseite. Ändert
  sich die Lizenz, alle diese Stellen gemeinsam nachführen.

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
7. Bestehende Definitionen in den Präambel-Dateien (`praeambel/`) nie
   entfernen, umbenennen, umordnen oder kommentieren; nur gezielt ergänzen.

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
- Definitionen, Sätze und Beispiele in den vorhandenen Umgebungen
  (`praeambel/umgebungen.tex`).
- **Blaue Kästen (`kernformel`) nach fester Regel.** Gekastet wird genau die
  *Grundgleichung*, und zwar einmal, an der Stelle ihrer allgemeinen Form:
  1. Naturgesetze, Axiome und Hauptsätze (Newtonsche Axiome,
     Gravitationsgesetz, Erhaltungssätze, Drallsatz, Hauptsätze der
     Thermodynamik, Zustandsgleichungen);
  2. Definitionen der Grundgrössen, mit denen das weitere Skript rechnet
     (z. B. $\vec v$, $\vec a$, Arbeit, Schwerpunkt, Trägheitsmoment,
     Wärmekapazität, Entropie);
  3. das allgemeine Ergebnis eines Abschnitts, auf das später ohne neue
     Herleitung zurückgegriffen wird (z. B. Bewegungsgleichung und Lösung
     jedes Oszillatortyps, Poisson-Gleichungen, Carnot-Wirkungsgrad).

  Nicht gekastet: Spezialfälle und Anwendungen (Wurf, Rakete, Präzession,
  Einschwingen, irreversible Maschine), Umformungen oder Wiederholungen einer
  bereits gekasteten Formel, Zwischenschritte, Beispielresultate, Zahlenwerte
  und reine Textaussagen. Immer `kernformel` mit nummerierter Gleichung;
  `\zentral{…}` wird nicht mehr verwendet (Definition bleibt bestehen). Jede
  gekastete Formel erscheint auch in der `formeluebersicht` des Kapitels.

## Layout (nicht ändern ohne Auftrag)

- Zeilenabstand 1,5; Überschriften und Kapitelnummern schwarz; Kopf- und
  Fusslinie schwarz 0,6 pt; Ränder gemäss `geometry` in `praeambel/pakete.tex`.
- Formelabstände: global über `\formelabstaende` (15 pt, kurz 12 pt), in
  Kästen 11 pt; in `kernformel`-Boxen alle vier Display-Skips (auch die
  «short»-Varianten) explizit 3 pt, sonst entsteht Leerraum in der Box.
- Tabellenbeschriftungen stehen **unter** den Tabellen (`captionsetup` in
  `pakete.tex`). Keine Aufzählung direkt am Kopf eines Kastens, sonst rutscht
  der erste Punkt in die Kopfzeile: einen Einleitungssatz davor setzen.
- Vektoren mit Pfeil (`\vec`); ob künftig fett gesetzt wird, entscheidet die
  Herausgeberin. Kapitelübersichten am Kapitelanfang bleiben.
- Anhang B ohne Daten (semesterneutral), Anhang C nach Kapiteln gegliedert.
- Herleitungen lieber zu ausführlich als zu knapp.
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

## Inhalt und Stand

Stand: alle 28 Vorlesungen des HS26 und der Mathematik-Crashkurs (UE1–UE7)
sind eingearbeitet (Stand-Angabe in `main.tex`). Rund 336 Seiten, gut 150
Abbildungen, knapp 60 Verständnisfragen.

| Kapitel | Datei | Abschnitte |
|---|---|---|
| Vorwort | `kapitel/00_vorwort.tex` | Zweck, Aufbau, Dank |
| 1 Einführung | `01_einfuehrung.tex` | Methoden der Physik; Grössen und Einheiten (SI-Tabelle `tab:si`, Vorsätze `tab:vorsaetze`); Aufbau der Mechanik |
| 2 Kinematik | `02_kinematik.tex` | Ort/Bahn; Geschwindigkeit; Beschleunigung; einfache Bewegungen (Würfe, Kreisbewegung) |
| 3 Dynamik | `03_dynamik.tex` | Newtonsche Axiome; beschleunigte Bezugssysteme (Schein-, Coriolis-, Zentrifugalkraft); Gravitation |
| 4 Erhaltungsgrössen | `04_erhaltungsgroessen.tex` | Energie; Impuls; Drehimpuls; Zweikörperproblem und Kepler |
| 5 Starre Körper | `05_starre_koerper.tex` | Schwerpunkt; Statik; Bewegung, Trägheitstensor; Kreisel; Rollen |
| 6 Schwingungen | `06_schwingungen.tex` | harmonisch; gedämpft; erzwungen (Resonanz); Überlagerung/Schwebung; gekoppelt (mit Ausblick Chaos) |
| 7 Thermodynamik | `07_thermodynamik.tex` | Zustände/Prozesse; Temperatur, Wärme (0. HS); ideales Gas, kinetische Gastheorie; 1. HS; Zustandsänderungen und Kreisprozesse (Carnot, Stirling, Wärmepumpe, Kältemaschine); Entropie (statistisch und nach Clausius, 2. HS); Phasenübergänge; reale Gase (Van der Waals) |
| Anhang A | `anhang/a_mathematische_hilfsmittel.tex` | ganzer Mathematik-Crashkurs, thematisch: Vektoren, Analysis, Taylor, Matrizen, krummlinige Koordinaten, Mehrfachintegrale, Vektoranalysis, Kegelschnitte, komplexe Zahlen, DGL (inkl. `sec:dgl-vorgehen`, `sec:federkette`) |
| Anhang B | `b_vorlesungsuebersicht.tex` | welche Vorlesung zu welchem Abschnitt (longtable) |
| Anhang C | `c_formelsammlung.tex` | Symbole, die von der offiziellen Formelsammlung abweichen |
| Anhang D | `d_loesungen.tex` | Lösungen der Verständnisfragen, ein `\section` pro Kapitel |
| Anhang E | `anhang/notationsverzeichnis.tex` | Notation und Symbole (Schreibweisen, Symbole nach Kapiteln) |

Neuer Stoff der Mathematik-Übungen gehört in Anhang A; die Kapitel verweisen
mit `\cref` dorthin. Ein neues Semester mit derselben Vorlesung: Stand,
Vorlesungsübersicht und Titel nur nach Absprache mit der Herausgeberin
anpassen.

## Notation im Detail

- Makros nur aus `praeambel/notation.tex`: `\vec`, `\uv`, `\dd`, `\dv`, `\tx`,
  Einheiten mit `siunitx` (`\SI{9.81}{m/s^2}`).
- Mechanik: kinetische Energie `T` (Kap. 6: `E_kin`, dort `T` = Periode),
  potentielle Energie `U`, Federkonstante `D`, Schwerpunkt `\vec r_S`,
  Inertialsystem `S`, bewegtes System `S'` mit `\vec R, \vec V, \vec A`.
- Schwingungen: Abklingkonstante `δ`, Dämpfungsgrad `ξ = δ/ω_0`,
  Frequenzverhältnis `η = Ω/ω_0`, Amplitude `A_0`, Anfangsauslenkung `x_0`,
  laminare Reibung `F_R = -b v` (Kugel `b = 6πηR` als Spezialfall). Bei
  gekoppelten Pendeln `D/m`; `κ` nur im Kriechfall.
- Thermodynamik: Stoffmenge `ν`, erster Hauptsatz `ΔU = ΔQ + ΔW` (am System
  verrichtete Arbeit positiv), Adiabatenexponent `κ`, Reservoirs `T_h`
  (heiss) und `T_k` (kalt), Wirkungsgrad `η`, Leistungszahl `ε`,
  Multiplizität `Ω`, `S = k ln Ω`.
- Weicht ein Symbol von der offiziellen Formelsammlung ab (z. B. dort `J`
  statt `I` für das Trägheitsmoment, `ρ` statt `δ` für die
  Abklingkonstante), Zeile in Anhang C ergänzen.
- Labels: `kap:`, `sec:`, `def:`, `satz:`, `ax:`, `bsp:`, `bem:`, `eq:`,
  `fig:`, `tab:`; Fragen `kX-n`. Verweise immer mit `\cref`.

## Technische Hinweise

- Abbildungen erzeugen braucht Python 3 mit numpy, matplotlib (mit `usetex`,
  also LaTeX), shapely. Graphen: `python3 grafiken/plots.py <name>`, Skizzen:
  `python3 grafiken/figuren.py <name>`. Ohne Namen werden alle erzeugt (dauert).
- In `grafiken/abb/skizze.py` ist die automatische Labelplatzierung bewusst
  abgeschaltet. Meldungen der Überlappungsprüfung sind oft Fehlalarme: visuell
  beurteilen. `halo=True` für Labels, die bewusst auf feinen Linien stehen.
  Beim Anker gibt die Richtung an, wo der Text vom Punkt aus liegt («ne» =
  oben rechts). `mass()` setzt die Beschriftung in Ankerrichtung vom
  Masspfeil weg.
- `formeluebersicht` nutzt `\Needspace*`, damit kein leerer Tabellenkopf
  stehen bleibt; in `03_dynamik.tex` steht vor dem Beispiel Federkarussell
  bewusst ein `\pagebreak`.
- Steht eine Kernformel direkt am Anfang eines Satzes, vorher `\leavevmode\par`.
- `werkzeuge/gliederung.py` (Gliederung als JSON für das Rückmeldeformular)
  und `werkzeuge/kapitel_pdf.py` (Inhaltsverzeichnis,
  Kapitel-PDFs mit angehängten Lösungen, Anhang-PDFs)
  laufen im Workflow; neue Kapitel brauchen dort nichts Zusätzliches.
- Cloud-Sitzungen können Repository-Einstellungen, Secrets, Releases und
  Actions nicht direkt ändern; das erledigt eine Person mit Owner-Rechten auf
  github.com. Releases entstehen ausschliesslich durch den Workflow.
- Wird der Push an die neue Repository-URL abgelehnt, funktioniert die alte
  URL `https://github.com/physik1/skript` (leitet auf dieses Repository um).

## Rückmeldungen und Issues

- Fehler und Vorschläge kommen als Issues (Formulare `1-fehler`,
  `2-vorschlag`, Labels `fehler`/`vorschlag`) oder über das
  Rückmeldeformular der Begleitseite (Label `rückmeldung`, enthält Kapitel
  und Abschnitt aus der Gliederung).
- Bearbeiten: Stelle prüfen, korrigieren, kompilieren, pushen, im Issue kurz
  sachlich antworten und schliessen. Inhaltliche Diskussionen in den GitHub
  Discussions.
- Meldungen von der Begleitseite enthalten oft markierte Stellen: zitierten
  Text, Seite und Kapitel aus dem Skript-Viewer und teils einen eingebetteten
  Bildausschnitt der Seite. Die gedruckte Seitenzahl kann sich seit der
  Meldung verschoben haben; die Stelle über Text bzw. Abschnitt suchen.
- Nicht jede Meldung ist richtig: physikalisch prüfen, bei Zweifel nachfragen.

## Begleitseite physik1.github.io (separates Repository)

Das Repository `physik1/physik1.github.io` hat eine eigene, ausführliche
`CLAUDE.md` (Aufbau, Formate, Worker, Forum, Verwaltung). Kurzfassung:

- Statische Seite aus `main` (GitHub Pages). Inhalte in `seiten/*.html`,
  Generator `werkzeuge/bauen.py` (nummeriert Abbildungen, baut
  Formelsammlung, Übungen, Zusammenfassungen). Vor jedem Push pullen: der
  Skript-Workflow committet dort selbst (Ordner `skript/`).
- Inhalte eigenständig formulieren, semesterneutral (kein «HS26»), kein
  Hinweis auf «offiziell», keine Skizzen der Dozentin übernehmen, keine
  Mitschriften, Übungsserien oder die offizielle Formelsammlung hochladen.
  Notation wie im Skript.
- Kurzformate (DSL) je Kapitel `kN`: `seiten/kernideen/`, `seiten/genauer/`
  («Genauer erklärt»-Overlays), `seiten/uebungen/` (Aufgaben mit Zahl- bzw.
  Auswahl-Eingabe, `werkzeuge/uebungen.py`), `seiten/zusammenfassung/`,
  `seiten/formeln.txt` (Formelsammlung). Mathematik-Teil als Kapitel `M`
  (`seiten/mathematik.html`, Dateien `kM.*`).
- Abbildungen als Canvas-Funktionen in `assets/abb/kN.js`, Simulationen in
  `assets/sims/<name>.js` (Standardwiedergabe Zeitlupe 0,5×). Farbcode wie
  im Skript.
- Stil: sachliche Überschriften (Fachbegriffe), keine Werbe- oder
  Slogan-Texte, keine rhetorischen Fragen; Infoboxen formal mit
  Grössenordnungen, keine Alltagsanalogien.
- KaTeX-Fallen: kein `\,'` und kein `\,^\circ` (stattdessen `^{\,\prime}`,
  `\,{}^\circ`).
- Wird das Skript um neuen Stoff erweitert, die entsprechenden Abschnitte,
  Übungen, Zusammenfassung und Formelsammlung der Begleitseite nachführen.
- Vor einer Meldung lokal prüfen (`python3 -m http.server`), bei 1440, 1920
  und 2560 px Breite sowie auf Handybreite.

## Versionsverlauf und Rückgängigmachen

- Jede Änderung ist ein Commit auf `main`. Bei Pull Requests fasst die
  Squash-Übernahme alles zu **einem** Commit mit dem Titel des Pull Requests
  zusammen. Titel und Commit-Nachrichten deshalb auf Deutsch und so, dass
  man später versteht, was geändert wurde.
- Verlauf ansehen: auf GitHub «Commits» (Startseite des Repositorys) oder
  der Verlauf einer einzelnen Datei («History»). Da `Physik1_Skript_HS26.pdf`
  bei jeder Änderung mitkommt, lässt sich das PDF jedes früheren Stands dort
  herunterladen. Zusätzlich je Vorlesungsstand ein Release.
- Eine Änderung zurücknehmen:
  - im übernommenen Pull Request auf **«Revert»** klicken: GitHub erstellt
    einen Pull Request, der die Änderung rückgängig macht; er wird wie jeder
    andere automatisch übernommen;
  - oder dem KI-Agenten auftragen, z. B. «Nimm die Änderung ‹…› vom 18.12.
    zurück». Der Agent sucht den Commit und verwendet `git revert <commit>`
    (neuer Commit, der Verlauf bleibt erhalten), nie `git reset` oder
    force-push.
- Nichts wird endgültig gelöscht: Jeder frühere Stand bleibt im Verlauf
  abrufbar.

## Pull Requests und automatische Übernahme

- Werkzeuge, die nur Pull Requests erstellen (z. B. Codex/ChatGPT), oder
  Sitzungen, die nicht direkt pushen dürfen, öffnen einen Pull Request gegen
  `main`. Der Workflow `.github/workflows/automerge.yml` übernimmt jeden
  Pull Request aus einem Branch dieses Repositorys automatisch, sobald der
  Build gelingt (Squash, Branch wird gelöscht), und stösst danach Release
  bzw. Veröffentlichung an. Das gilt unabhängig vom Werkzeug (Codex, Claude
  oder von Hand).
- Schlägt der Build fehl, bleibt der Pull Request offen; der Fehler steht
  unter «Checks». Mit dem Label `nicht-mergen` bleibt ein Pull Request
  bewusst offen (z. B. zum Durchsehen).
- Pull Requests aus Forks werden nie automatisch übernommen.

## Was nicht ins Repository gehört

- Mitschriften, Folien, Übungsserien, offizielle Formelsammlung (siehe oben).
- Private Notizen, Zugangsdaten, Tokens.
- Hinweise auf Fehler in den Quellen; das Skript enthält einfach die korrekte
  Fassung.
