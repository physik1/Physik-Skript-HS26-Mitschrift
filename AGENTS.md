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
- Vor dem Push kompilieren (`latexmk -pdf main.tex`, warnungsfrei) und das PDF
  prüfen; `Physik1_Skript_HS26.pdf` im Root ersetzen. Der Workflow baut danach
  Release und Begleitseite automatisch.
- Bestehende Definitionen in den Präambel-Dateien (`praeambel/`) nie
  entfernen, umbenennen, umordnen oder kommentieren; nur gezielt ergänzen.
- Mitschriften, Folien, Übungsserien und die offizielle Formelsammlung nie
  ins Repository legen (öffentlich).
- Abbildungen nur mit den Python-Werkzeugen in `grafiken/`, Farbcode und
  Notation gemäss CLAUDE.md.
