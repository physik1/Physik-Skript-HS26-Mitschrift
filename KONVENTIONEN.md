# Konventionen und Arbeitsablauf

Dieses Dokument richtet sich an alle, die am Skript mitschreiben. Für einen
Überblick siehe [README](README.md).

## Aufbau des Repositorys

```
main.tex                       Hauptdatei: Titelseite, Reihenfolge der Kapitel,
                               Stand in \date{Stand: Vorlesung NN (...)}
praeambel/pakete.tex           Pakete, Satzspiegel, Kopf- und Fusszeile
praeambel/umgebungen.tex       Definition, Satz, Axiom, Bemerkung, Beispiel,
                               Herleitung, \experiment{...}, \zentral{...},
                               kernformel, formeluebersicht, \kapiteluebersicht
praeambel/farben.tex           Farbcode
praeambel/notation.tex         verbindliche Makros (\vec, \uv, \dd, \dv, \tx, ...)
abbildungen/<name>.tex         eine Abbildung pro Datei (nur \includegraphics)
abbildungen/pdf/<name>.pdf     Skizzen aus grafiken/figuren.py (committet)
abbildungen/plots/<name>.pdf   Funktionsgraphen aus grafiken/plots.py (committet)
grafiken/abb/                  Python-Bibliothek für Skizzen (Stil, Geometrie)
grafiken/kapN.py, anhang.py    Skizzen je Kapitel; Aufruf über grafiken/figuren.py
grafiken/plots.py              Funktionsgraphen mit matplotlib
kapitel/NN_<thema>.tex         ein File pro Kapitel
anhang/                        Anhänge A–E (E: Notation und Symbole)
docs/                          Vorschaubild für das README
.github/workflows/skript.yml   automatischer Build und Releases
.github/ISSUE_TEMPLATE/        Formulare für Fehlermeldungen und Vorschläge
Physik1_Skript_HS26.pdf        aktuelle Fassung (nach jeder Änderung neu kompilieren und ersetzen)
```

## Neue Vorlesungen einarbeiten

1. Stoff dem passenden Kapitel bzw. Abschnitt zuordnen; ein neues Thema der
   Vorlesung (z. B. «5 Schwingungen») erhält ein neues File
   `kapitel/05_<thema>.tex`, das in `main.tex` eingebunden wird.
2. Wiederholungen zu Beginn einer Vorlesung nicht doppelt aufnehmen, sondern
   bestehende Abschnitte höchstens präzisieren. Nachträge an der systematisch
   richtigen Stelle einfügen.
3. Zeile in `anhang/b_vorlesungsuebersicht.tex` ergänzen und den Stand im
   `\date{...}` von `main.tex` nachführen.
4. Neue Symbole im Symbolverzeichnis (`anhang/notationsverzeichnis.tex`) mit
   Bedeutung, SI-Einheit und Abschnitt der Einführung eintragen, neue
   mathematische Werkzeuge im Anhang A.
5. Am Kapitelende `\rueckblick`, `formeluebersicht` und die
   Verständnisfragen (Lösungen in `anhang/d_loesungen.tex`) nachführen und
   neue Begriffe mit `\index{...}` ins Stichwortverzeichnis aufnehmen.
6. Jede neue Abbildung einzeln und im fertigen PDF auf Überlappungen prüfen.

## Konventionen

- Didaktik: Erklärungen stehen im Fliesstext (Motivation vor der Formel,
  Begründung jedes Schritts, Bedeutung der Terme, Grenzfälle, Bezüge zu
  anderen Kapiteln), nicht in separaten Kästen.

- Titelseite nennt die Vorlesung von Prof. Dr. Daniela Rupp; kein Verfassername
  im Klartext. Zeilenabstand 1,5
  (`\onehalfspacing`), Tabellen einzeilig.
- Kopfzeile: Kapitel links, Abschnitt rechts, feine graue Linie; Seitenzahl
  unten rechts; Kopf- und Fusslinie schwarz (0,6 pt). Satzspiegel per geometry: Ränder 25 mm seitlich, 17 mm oben, 15 mm unten. Überschriften schwarz (kein Blau), Kapitelköpfe mit grosser schwarzer Nummer.
- Das Skript kompiliert ohne Warnungen (auch auf Overleaf); neue Warnungen beheben.
- Definitions-, Satz- und Beispielboxen dürfen umbrechen (verhindert halb
  leere Seiten); sie beginnen erst, wenn noch etwa sechs Zeilen Platz sind.
- In Kapitel 6 heisst die kinetische Energie $E_\text{kin}$, weil $T$ dort
  die Periodendauer ist.
- Weichen neue Symbole von der Formelsammlung ab, Tabelle in Anhang C
  ergänzen.
- Deutsch mit Schweizer Rechtschreibung (kein ß), Anführungszeichen mit
  `\enquote{...}` bzw. «...».
- Vektoren `\vec{r}`, Einheitsvektoren `\uv{x}`, aufrechtes Differential
  `\dd x`, Ableitungen `\dv{x}{t}`, Text-Indizes `F_\tx{res}`, Einheiten mit
  `siunitx` (`\SI{9.81}{m/s^2}`).
- Bezugssysteme: Inertialsystem `S`, bewegtes System `S'`; gestrichene Grössen
  in `S'`; `\vec R, \vec V, \vec A` für die Bewegung des Ursprungs von `S'`.
- Kinetische Energie `T`, potentielle Energie `U`, Federkonstante `D`,
  Gravitationsfeld `\vec g`, Schwerpunkt `\vec r_S`.
- Demonstrationsexperimente nur kurz mit `\experiment{...}` vermerken;
  Clicker-Fragen und Anekdoten werden nicht aufgenommen.
- Labels: `kap:`, `sec:`, `def:`, `satz:`, `ax:`, `bsp:`, `bem:`, `eq:`,
  `fig:`; Verweise mit `\cref{...}`.
- Skizzen in Python mit der Bibliothek `grafiken/abb` (Funktion mit
  `@abbildung("<name>")` in `grafiken/kapN.py`, erzeugen mit
  `python3 grafiken/figuren.py <name>`), PDF in `abbildungen/pdf/`.
  `abbildungen/<name>.tex` enthält nur das `\includegraphics`, eingebunden mit
  `\input{abbildungen/<name>}` in einer `figure`-Umgebung (nie innerhalb eines
  Kastens), Label `fig:<name>`. Farbcode aus `praeambel/farben.tex`: Ort blau,
  Geschwindigkeit grün, Beschleunigung orange, Kraft rot, Drehgrössen violett,
  Energie türkis, Hilfslinien grau.
- Gliederung im Satz: Definitionen und Axiome mit blauem Balken, Sätze grau
  gerahmt, Beispiele mit dünnem Balken; Grundgleichungen in der Umgebung
  `kernformel` (mit Gleichungsnummer), ausgewählt nach der Regel in
  `CLAUDE.md` (Abschnitt «Stil und Didaktik»). Steht eine Kernformel direkt
  am Anfang eines Satzes, vorher `\leavevmode\par` setzen.
- Jedes Kapitel beginnt mit `\kapiteluebersicht` und endet mit
  `\rueckblick`, einer `formeluebersicht` (Zeilen
  `\fu{Name}{Formel}{Gültigkeit}{label}`) und `\verstaendnisfragen`
  (`\frage{kX-n}{...}`, Lösung `\loesung{kX-n}` in Anhang D).
- Funktionsgraphen (berechnete Kurven) nicht in pgfplots, sondern in
  `grafiken/plots.py` als eigene Funktion anlegen; Farben aus dem Farbcode
  oben, Achsen mit `physikachsen(...)`, Grösse in Endgrösse (keine
  Skalierung beim Einbinden). `abbildungen/<name>.tex` enthält dann nur
  `\includegraphics{abbildungen/plots/<name>.pdf}`. Nach Änderungen
  `python3 grafiken/plots.py <name>` ausführen und das PDF mitcommitten.
- Skizzen nutzen nur die zentralen Stile aus `praeambel/farben.tex`
  (`kraft`, `geschw`, `ort`, `hilf`, `achse`, `mass`, `koerper`, `schraffur`
  usw.) statt eigener Strichstärken und Pfeilspitzen. Beschriftungen sind
  automatisch `\small`; Wände und Böden mit `schraffur` bzw. `\bodenstrich`.
  Beschriftungen nie auf Körperkanten setzen, notfalls mit feiner
  Hinweislinie nach aussen ziehen.
