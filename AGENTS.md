# Anleitung für KI-Agenten (Codex, ChatGPT, Claude u. a.)

Verbindlich ist [CLAUDE.md](CLAUDE.md). Die Datei heisst nach einem der
Werkzeuge, gilt aber unverändert für **jeden** KI-Agenten, der in diesem
Repository arbeitet. Vor der ersten Änderung vollständig lesen, ebenso
[KONVENTIONEN.md](KONVENTIONEN.md).

Kurz das Wichtigste:

- Deutsch mit Schweizer Rechtschreibung (kein ß); formeller ETH-Lehrbuchstil,
  Erklärungen physikalisch-mathematisch, keine Alltagsanalogien.
- Vor jeder Änderung den neusten Stand von `main` holen. Änderungen gehen
  direkt auf `main`; erlaubt die Umgebung nur Pull Requests, einen Pull
  Request gegen `main` öffnen. Nie force-pushen.
- Pull Requests übernimmt der Workflow `automerge.yml` automatisch: Er
  kompiliert, legt das neue PDF dazu und führt per Squash in `main`
  zusammen; Release und Begleitseite folgen von selbst. Ein PDF muss also
  nicht selbst erzeugt werden. Bei einem Kompilierfehler bleibt der Pull
  Request offen (Log unter «Checks»). Label `nicht-mergen` verhindert die
  Übernahme.
- Vor dem Push kompilieren (`latexmk -pdf main.tex`, warnungsfrei) und das PDF
  prüfen; `Physik1_Skript_HS26.pdf` im Root ersetzen. Der Workflow baut danach
  Release und Begleitseite automatisch.
- Bestehende Definitionen in den Präambel-Dateien (`praeambel/`) nie
  entfernen, umbenennen, umordnen oder kommentieren; nur gezielt ergänzen.
- Mitschriften, Folien, Übungsserien und die offizielle Formelsammlung nie
  ins Repository legen (öffentlich).
- Abbildungen nur mit den Python-Werkzeugen in `grafiken/`, Farbcode und
  Notation gemäss CLAUDE.md.
- Versionsverlauf: Jede Änderung ist ein Commit mit verständlichem deutschem
  Titel. Zurücknehmen nur mit `git revert` bzw. dem «Revert»-Knopf im
  übernommenen Pull Request, nie mit `git reset` oder force-push (Details im
  Abschnitt «Versionsverlauf und Rückgängigmachen» der CLAUDE.md).

Wechselt man das Werkzeug (z. B. von Codex zu Claude oder umgekehrt), gilt
alles unverändert: Claude liest CLAUDE.md, andere Agenten diese Datei.
