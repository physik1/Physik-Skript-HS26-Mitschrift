"""Gliederung des Skripts (Kapitel und Abschnitte mit Nummern) als JSON.

Liest die \\input-Reihenfolge aus main.tex und darin \\chapter/\\section.
Wird vom Workflow für das Rückmeldeformular der Website verwendet:
    python3 werkzeuge/gliederung.py > gliederung.json
"""
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent


def klammer(text: str, start: int) -> tuple[str, int]:
    """Inhalt der geschweiften Klammer ab text[start] == '{' (verschachtelt)."""
    tiefe, i = 0, start
    while i < len(text):
        if text[i] == "{":
            tiefe += 1
        elif text[i] == "}":
            tiefe -= 1
            if tiefe == 0:
                return text[start + 1:i], i + 1
        i += 1
    return text[start + 1:], len(text)


def sauber(titel: str) -> str:
    titel = re.sub(r"\\texorpdfstring\{(.*?)\}\{(.*?)\}", r"\2", titel)
    titel = re.sub(r"\$([^$]*)\$", r"\1", titel)
    titel = re.sub(r"\\(emph|textbf|textit|mathrm|mathbf|text)\{([^{}]*)\}", r"\2", titel)
    titel = re.sub(r"\\[a-zA-Z]+\s*", "", titel)
    return re.sub(r"\s+", " ", titel.replace("~", " ").replace("{", "").replace("}", "")).strip()


def main() -> None:
    haupt = (WURZEL / "main.tex").read_text(encoding="utf-8")
    teil = haupt.split("\\mainmatter", 1)[-1].split("\\backmatter", 1)[0]
    kapitel, anhang, nk, na = [], False, 0, 0
    for zeile in teil.splitlines():
        zeile = zeile.split("%", 1)[0]
        if "\\appendix" in zeile:
            anhang = True
        m = re.search(r"\\input\{([^}]+)\}", zeile)
        if not m:
            continue
        datei = WURZEL / (m.group(1) + ("" if m.group(1).endswith(".tex") else ".tex"))
        text = re.sub(r"(?<!\\)%.*", "", datei.read_text(encoding="utf-8"))
        for b in re.finditer(r"\\(chapter|section)(\*?)\s*(\[[^\]]*\])?\s*(?=\{)", text):
            if b.group(2):
                continue
            titel, _ = klammer(text, b.end())
            if b.group(1) == "chapter":
                if anhang:
                    na += 1
                    nr = chr(ord("A") + na - 1)
                else:
                    nk += 1
                    nr = str(nk)
                kapitel.append({"nr": nr, "titel": sauber(titel), "abschnitte": []})
            elif kapitel:
                k = kapitel[-1]
                k["abschnitte"].append({"nr": f'{k["nr"]}.{len(k["abschnitte"]) + 1}', "titel": sauber(titel)})
    json.dump(kapitel, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
