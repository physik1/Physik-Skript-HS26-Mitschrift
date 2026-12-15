"""Zentraler Stil: Farben, Strichstärken, Schrift (wie praeambel/farben.tex)."""
import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402


def rgb(r, g, b):
    return (r / 255, g / 255, b / 255)


def mische(c1, c2, t):
    """Lineare Mischung zweier Farben, t = 0 -> c1, t = 1 -> c2."""
    return tuple((1 - t) * a + t * b for a, b in zip(c1, c2))


WEISS = (1, 1, 1)
SCHWARZ = (0, 0, 0)

# Farbcode (Bedeutung im ganzen Skript einheitlich), leicht gedämpft
ORT = rgb(28, 84, 150)        # Ort, Lage, Radiusvektoren
GESCHW = rgb(22, 128, 74)     # Geschwindigkeit
BESCHL = rgb(214, 112, 20)    # Beschleunigung
KRAFT = rgb(190, 32, 44)      # Kräfte
DREH = rgb(118, 50, 140)      # Drehgrössen (omega, L, M, Winkel)
ENERGIE = rgb(0, 128, 128)    # Energie, Potential
HILF = rgb(125, 125, 125)     # Hilfs- und Masslinien
TEXT = rgb(25, 25, 25)

# Körper: kühles Blaugrau mit Verlauf
KOERPER_HELL = rgb(232, 238, 246)
KOERPER = rgb(198, 213, 233)
KOERPER_DUNKEL = rgb(140, 163, 196)
KONTUR = rgb(38, 56, 92)
AKZENT = rgb(120, 150, 200)   # hervorgehobene Teile (Scheibe dz, Masse)
METALL_HELL = rgb(236, 236, 238)
METALL = rgb(196, 198, 204)
METALL_DUNKEL = rgb(128, 131, 140)
BODEN = rgb(150, 150, 150)
WASSER = rgb(206, 228, 244)

# Strichstärken in pt
LW_HILF = 0.5
LW_MASS = 0.5
LW_ACHSE = 0.6
LW_KONTUR = 0.8
LW_VEKTOR = 1.1
LW_BAHN = 1.3
LW_KURVE = 1.4

# Pfeilspitzen in cm (Stealth-Form)
SPITZE_L = 0.26
SPITZE_B = 0.18
SPITZE_KLEIN_L = 0.17
SPITZE_KLEIN_B = 0.11

SCHRIFT = 10  # pt, wie \small im Skript
ABSTAND_LABEL = 0.08  # cm Mindestabstand Beschriftung - Linie

plt.rcParams.update({
    "text.usetex": True,
    "text.latex.preamble": r"""
        \usepackage[T1]{fontenc}
        \usepackage{lmodern}
        \usepackage{amsmath,amssymb}
        \usepackage{esvect}
        \usepackage{mathtools}
        \makeatletter
        \renewcommand{\vec}[1]{\@ifnextchar_{\mathrlap{\vv{#1}}\phantom{#1}}{\vv{#1}}}
        \makeatother
        \newcommand{\tx}[1]{\text{\normalfont #1}}
        \newcommand{\abs}[1]{\left\lvert #1 \right\rvert}
        \newcommand{\dd}{\mathop{}\!\mathrm{d}}
        \newcommand{\uv}[1]{\hat{#1}}
        \newcommand{\IS}{S}
        \newcommand{\BS}{S'}
    """,
    "font.family": "serif",
    "font.size": SCHRIFT,
    "axes.linewidth": LW_ACHSE,
    "lines.solid_capstyle": "round",
    "lines.solid_joinstyle": "round",
    "lines.dash_capstyle": "butt",
    "savefig.transparent": True,
    "pdf.fonttype": 42,
})

STRICH_HILF = (0, (3.2, 2.2))
STRICH_VERDECKT = (0, (2.4, 1.8))
