# Mitarbeiten

Danke für das Interesse am Skript! Es gibt zwei Arten mitzuhelfen.

## 1. Rückmeldung geben (ohne Vorkenntnisse)

Der einfachste und wichtigste Beitrag: Fehler und Unklarheiten melden.

- **Fehler** (falsche Formel, Vorzeichen, Tippfehler, Abbildung):
  [Formular «Fehler im Skript»](https://github.com/physik1/Physik-Skript-HS26-Mitschrift/issues/new?template=1-fehler.yml)
- **Verbesserungsvorschlag** (schwer verständlich, Zwischenschritt fehlt,
  Abbildung wäre hilfreich):
  [Formular «Verbesserungsvorschlag»](https://github.com/physik1/Physik-Skript-HS26-Mitschrift/issues/new?template=2-vorschlag.yml)
- **Fragen zum Stoff und Austausch:**
  [Discussions](https://github.com/physik1/Physik-Skript-HS26-Mitschrift/discussions)

Bitte immer die Stelle angeben: gedruckte Seitenzahl (unten rechts),
Abschnitt und Gleichungs- oder Abbildungsnummer, dazu den Stand auf der
Titelseite («Vorlesung NN»). Vor dem Melden kurz unter
[Issues](https://github.com/physik1/Physik-Skript-HS26-Mitschrift/issues)
nachsehen, ob die Stelle schon gemeldet ist; dann dort ein 👍 oder einen
Kommentar ergänzen.

## 2. Selbst am Text arbeiten

Voraussetzungen: Git, eine LaTeX-Installation (TeX Live/MiKTeX) oder
Overleaf; für Abbildungen zusätzlich Python 3 mit matplotlib und numpy.

1. Repository forken bzw. klonen, Änderung in den passenden Dateien
   vornehmen (siehe [Aufbau](README.md#aufbau-des-repositorys)).
2. Die verbindlichen Regeln in [KONVENTIONEN.md](KONVENTIONEN.md) einhalten,
   insbesondere:
   - Deutsch mit Schweizer Rechtschreibung (kein ß), Anführungszeichen «…».
   - Notation nur über die Makros aus `praeambel/notation.tex`
     (`\vec`, `\uv`, `\dd`, `\dv`, `\tx`, `\SI`).
   - Erklärungen formal und physikalisch begründet im Fliesstext
     (Motivation, Zwischenschritte, Deutung, Grenzfälle), keine
     Alltagsanalogien.
   - Wichtige Formeln abgesetzt, kurze Absätze, Zwischenüberschriften.
   - Abbildungen in Python (`grafiken/`), Farbcode einhalten, jede Abbildung
     im fertigen PDF auf Überlappungen prüfen.
3. Mit `latexmk -pdf main.tex` kompilieren; es dürfen keine neuen Warnungen
   entstehen.
4. Pull Request mit kurzer Beschreibung öffnen. Der automatische Build
   prüft, ob das Skript kompiliert.

## Lizenz der Beiträge

Mit einem Beitrag (Pull Request, Text oder Abbildung in einem Issue oder in
den Discussions) erklärst du dich einverstanden, dass er unter den Lizenzen
des Repositorys steht: Inhalte unter
[CC BY-NC-SA 4.0](LICENSE), Quellcode unter der [MIT-Lizenz](LICENSE-CODE)
(siehe [README → Lizenz](README.md#lizenz)). Bitte nur eigene Texte und
Abbildungen einreichen, keine Inhalte aus Büchern, Folien oder anderen
geschützten Quellen.

## Neue Vorlesung einarbeiten

Ablauf siehe [KONVENTIONEN.md → Neue Vorlesungen einarbeiten](KONVENTIONEN.md#neue-vorlesungen-einarbeiten).
Am Schluss den Stand in `main.tex` (`\date{Stand: Vorlesung NN (...)}`) und im
README nachführen; nach dem Push auf `main` entsteht das Release
`stand-vlNN` mit dem PDF automatisch.
