#!/usr/bin/env python3
"""Funktionsgraphen des Skripts mit matplotlib erzeugen.

Aufruf (aus dem Hauptverzeichnis des Repositorys):

    python3 grafiken/plots.py            # alle Graphen
    python3 grafiken/plots.py veff       # nur einzelne Graphen

Die Graphen werden als Vektor-PDF nach ``abbildungen/plots/`` geschrieben
und von ``abbildungen/<name>.tex`` mit ``\\includegraphics`` eingebunden.
Die fertigen PDFs liegen im Repository, damit das Skript auch ohne Python
(z. B. auf Overleaf) kompiliert.

Schrift: Latin Modern über LaTeX (``text.usetex``), Grösse wie ``\\small``
im Skript (10 pt). Die Abbildungen werden in Originalgrösse eingebunden,
damit die Schrift exakt zum Text passt.

Farbcode wie in ``praeambel/farben.tex``.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

AUSGABE = Path(__file__).resolve().parent.parent / "abbildungen" / "plots"

# --- Farbcode (identisch zu grafiken/abb/stil.py und praeambel/farben.tex)
def rgb(r, g, b):
    return (r / 255, g / 255, b / 255)


ORT = rgb(28, 84, 150)
GESCHW = rgb(22, 128, 74)
BESCHL = rgb(214, 112, 20)
KRAFT = rgb(190, 32, 44)
DREH = rgb(118, 50, 140)
HILF = rgb(125, 125, 125)
ENERGIE = rgb(0, 128, 128)

CM = 1 / 2.54  # Zentimeter in Zoll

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
    """,
    "font.family": "serif",
    "font.size": 10,
    "axes.linewidth": 0.6,
    "lines.linewidth": 1.4,
    "lines.solid_capstyle": "round",
    "savefig.transparent": True,
    "pdf.fonttype": 42,
})

LW_HILF = 0.6
DASH_HILF = (0, (3.5, 2.5))


# --- Hilfsfunktionen -----------------------------------------------------
def physikachsen(ax, xlabel=None, ylabel=None, ursprung=False):
    """Achsen im Stil einer Physik-Skizze: nur zwei Achsen mit Pfeilspitzen,
    keine Skalen. ``ursprung=True`` legt die x-Achse durch y = 0."""
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if ursprung:
        ax.spines["bottom"].set_position(("data", 0))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines["left"].set_zorder(0.5)
    ax.spines["bottom"].set_zorder(0.5)
    # Pfeilspitzen
    yb = 0 if ursprung else ax.get_ylim()[0]
    ax.plot(1, yb, ">k", ms=4, transform=ax.get_yaxis_transform(),
            clip_on=False)
    xl = ax.get_xlim()[0]
    ax.plot(xl, 1, "^k", ms=4, transform=ax.get_xaxis_transform(),
            clip_on=False)
    if xlabel:
        ax.annotate(xlabel, xy=(1, yb), xycoords=ax.get_yaxis_transform(),
                    xytext=(6, 0), textcoords="offset points",
                    ha="left", va="center")
    if ylabel:
        ax.annotate(ylabel, xy=(xl, 1), xycoords=ax.get_xaxis_transform(),
                    xytext=(0, 6), textcoords="offset points",
                    ha="center", va="bottom")


def hilfslinie(ax, xs, ys):
    ax.plot(xs, ys, color=HILF, lw=LW_HILF, ls=DASH_HILF, zorder=1)


def doppelpfeil(ax, p, q, farbe="black", lw=0.8):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="<|-|>", color=farbe, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=7))


def speichern(fig, name):
    AUSGABE.mkdir(parents=True, exist_ok=True)
    fig.savefig(AUSGABE / f"{name}.pdf", bbox_inches="tight",
                pad_inches=0.02)
    plt.close(fig)
    print(f"  {name}.pdf")


# --- Kapitel 2 -----------------------------------------------------------
def bewegungsdiagramme():
    fig, axs = plt.subplots(1, 3, figsize=(14.5 * CM, 3.6 * CM))
    fig.subplots_adjust(wspace=0.45)
    t = np.linspace(0, 3, 200)
    a0, v0, x0 = 1.2, 0.6, 0.8
    daten = [
        (axs[0], np.full_like(t, a0), BESCHL, r"$a$", (0, 2.0), r"$a_0$"),
        (axs[1], v0 + a0 * t, GESCHW, r"$v$", (0, 4.6), r"$v_0$"),
        (axs[2], x0 + v0 * t + 0.5 * a0 * t**2, ORT, r"$x$", (0, 8.6),
         r"$x_0$"),
    ]
    for ax, y, farbe, lab, ylim, start in daten:
        ax.set_xlim(0, 3.3)
        ax.set_ylim(*ylim)
        ax.plot(t, y, color=farbe)
        physikachsen(ax, r"$t$", lab)
        ax.annotate(start, xy=(0, y[0]), xytext=(-6, 0),
                    textcoords="offset points", ha="right", va="center",
                    color=farbe)
    speichern(fig, "bewegungsdiagramme")


def senkrechter_wurf():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.0 * CM, 4.2 * CM))
    fig.subplots_adjust(wspace=0.55)
    g, v0 = 1.0, 1.0
    tm = v0 / g
    t = np.linspace(0, 2 * tm, 200)
    # links: Ort z(t)
    z = v0 * t - 0.5 * g * t**2
    hmax = v0**2 / (2 * g)
    a1.set_xlim(0, 2.45)
    a1.set_ylim(0, 0.72)
    a1.plot(t, z, color=ORT)
    hilfslinie(a1, [tm, tm], [0, hmax])
    hilfslinie(a1, [0, tm], [hmax, hmax])
    a1.text(-0.06, hmax, r"$h_\tx{max}$", ha="right", va="center")
    a1.text(tm, -0.04, r"$t_\tx{max}$", ha="center", va="top")
    a1.text(2 * tm, -0.04, r"$2t_\tx{max}$", ha="center", va="top")
    physikachsen(a1, r"$t$", r"$z$")
    # rechts: Geschwindigkeit v_z(t)
    a2.set_xlim(0, 2.45)
    a2.set_ylim(-1.25, 1.3)
    a2.plot(t, v0 - g * t, color=GESCHW)
    hilfslinie(a2, [0, 2 * tm], [-v0, -v0])
    hilfslinie(a2, [2 * tm, 2 * tm], [-v0, 0])
    a2.text(-0.06, v0, r"$v_0$", ha="right", va="center")
    a2.text(-0.06, -v0, r"$-v_0$", ha="right", va="center")
    a2.text(tm - 0.07, -0.08, r"$t_\tx{max}$", ha="right", va="top")
    a2.text(0.08, -0.55, r"Steigung $-g$", color=GESCHW, ha="left",
            va="center")
    physikachsen(a2, r"$t$", r"$v_z$", ursprung=True)
    speichern(fig, "senkrechter-wurf")


# --- Kapitel 3 -----------------------------------------------------------
def fluidreibung():
    fig, ax = plt.subplots(figsize=(6.0 * CM, 4.4 * CM))
    v = np.linspace(0, 2.2, 200)
    ax.set_xlim(0, 2.35)
    ax.set_ylim(0, 3.3)
    ax.plot(v, np.full_like(v, 0.9), color=KRAFT)
    ax.plot(v, 0.9 * v, color=ORT)
    vt = v[v <= 1.88]
    ax.plot(vt, 0.9 * vt**2, color=GESCHW)
    physikachsen(ax, r"$v$", r"$\abs{\vec F_\tx{R}}$")
    ax.text(2.25, 0.9, r"$n=0$: Gleit-, Rollreibung", color=KRAFT,
            va="center", ha="left")
    ax.text(2.25, 1.98, r"$n=1$: laminar", color=ORT, va="center",
            ha="left")
    ax.text(1.95, 3.18, r"$n=2$: turbulent", color=GESCHW, va="center",
            ha="left")
    speichern(fig, "fluidreibung")


# --- Kapitel 4 -----------------------------------------------------------
def potential_erde():
    fig, ax = plt.subplots(figsize=(9.0 * CM, 4.8 * CM))
    ax.set_xlim(0, 6.5)
    ax.set_ylim(-1.15, 0.45)
    r = np.linspace(1, 6.3, 300)
    ax.plot(r, -1 / r, color=ORT)
    physikachsen(ax, r"$r$", r"$U_G$", ursprung=True)
    hilfslinie(ax, [1, 1], [-1, 0])
    hilfslinie(ax, [1, 1.75], [-1, -1])
    ax.plot([1], [-1], "o", color="black", ms=3.5, zorder=5)
    ax.text(1, 0.05, r"$r_E$", ha="center", va="bottom")
    doppelpfeil(ax, (1.55, -1), (1.55, 0), farbe=ENERGIE)
    ax.text(1.72, -0.86, r"$E_\tx{Flucht} = G\,\dfrac{m_Em}{r_E}$",
            color=ENERGIE, va="center", ha="left")
    ax.text(3.7, -0.52, r"$U_G = -G\,\dfrac{m_Em}{r}$", color=ORT,
            ha="left", va="center")
    speichern(fig, "potential-erde")


def potentialkurve():
    def U(x):
        return 0.9 / (x - 0.3)**2 + 0.35 * (x - 1.6)**2 \
            - 0.05 * (x - 1.6)**3 + 0.3

    fig, ax = plt.subplots(figsize=(9.0 * CM, 5.0 * CM))
    ax.set_xlim(0, 6.3)
    ax.set_ylim(0, 4.6)
    x = np.linspace(0.75, 5.9, 400)
    ax.plot(x, U(x), color=ORT)
    E = 2.0
    # Umkehrpunkte und Minimum numerisch bestimmen
    xs = np.linspace(0.75, 5.9, 20001)
    d = U(xs) - E
    wechsel = xs[np.where(np.diff(np.sign(d)))[0]]
    x1, x2 = wechsel[0], wechsel[1]
    x0 = xs[np.argmin(U(xs))]
    ax.plot([0.6, 5.8], [E, E], color=ENERGIE, lw=1.0)
    ax.text(5.88, E, r"$E$", color=ENERGIE, va="center", ha="left")
    for xp, lab in ((x1, r"$x_1$"), (x2, r"$x_2$")):
        hilfslinie(ax, [xp, xp], [0, E])
        ax.text(xp, -0.12, lab, ha="center", va="top")
    hilfslinie(ax, [x0, x0], [0, U(x0)])
    ax.text(x0, -0.12, r"$x_0$", ha="center", va="top")
    xm = 2.75
    doppelpfeil(ax, (xm, U(xm)), (xm, E), farbe=GESCHW)
    doppelpfeil(ax, (xm, 0), (xm, U(xm)), farbe=ORT)
    ax.text(xm + 0.08, (U(xm) + E) / 2, r"$T$", color=GESCHW, va="center")
    ax.text(xm + 0.08, U(xm) / 2, r"$U$", color=ORT, va="center")
    # Kraft hangabwärts an der steigenden Flanke
    xk = 5.15
    ax.annotate("", xy=(xk - 0.6, U(xk) + 0.25), xytext=(xk, U(xk) + 0.25),
                arrowprops=dict(arrowstyle="-|>", color=KRAFT, lw=1.0,
                                mutation_scale=8, shrinkA=0, shrinkB=0))
    ax.text(xk - 0.3, U(xk) + 0.42, r"$F = -\dd U/\dd x$", color=KRAFT,
            ha="center", va="bottom")
    physikachsen(ax, r"$x$", r"$U$")
    speichern(fig, "potentialkurve")


def veff():
    fig, ax = plt.subplots(figsize=(10.5 * CM, 6.0 * CM))
    ax.set_xlim(0, 6.3)
    ax.set_ylim(-1.6, 1.6)
    r = np.linspace(0.3, 6.1, 600)
    zentr = 1 / r**2
    grav = -2 / r
    V = zentr + grav
    m = (zentr <= 1.62) & (r <= 4.0)
    mz = m & (r <= 3.5)   # endet vor der Beschriftung «E=0: Parabel»
    ax.plot(r[mz], zentr[mz], color=DREH, lw=1.0, ls=(0, (4, 2.5)),
            label=r"$\dfrac{L^2}{2\mu r^2}$")
    m = grav >= -1.62
    ax.plot(r[m], grav[m], color=ORT, lw=1.0, ls=(0, (4, 2.5)),
            label=r"$U_G$")
    m = V <= 1.62
    ax.plot(r[m], V[m], color="black", lw=1.6, label=r"$V_\tx{eff}$")
    # Energieniveaus
    def schnitt(E):
        d = V - E
        return r[np.where(np.diff(np.sign(d)))[0]]

    rh = schnitt(1.2)[0]
    ax.plot([rh, 6.0], [1.2, 1.2], color=ENERGIE, lw=0.9)
    rp = schnitt(0.0)[0]
    ax.plot([rp, 6.0], [0, 0], color=ENERGIE, lw=0.9)
    rmin, rmax = schnitt(-0.6)[:2]
    ax.plot([rmin, rmax], [-0.6, -0.6], color=ENERGIE, lw=0.9)
    hilfslinie(ax, [rmin, rmin], [-0.6, 0])
    hilfslinie(ax, [rmax, rmax], [-0.6, 0])
    ax.plot([1], [-1], "o", color=ENERGIE, ms=3.5, zorder=5)
    ax.text(4.6, 1.27, r"$E>0$: Hyperbel", color=ENERGIE, ha="center",
            va="bottom")
    ax.text(5.0, 0.07, r"$E=0$: Parabel", color=ENERGIE, ha="center",
            va="bottom")
    ax.text((rmin + rmax) / 2, -0.53, r"$E<0$: Ellipse", color=ENERGIE,
            ha="center", va="bottom")
    ax.text(0.8, -1.1, r"$E_\tx{min}$: Kreis", color=ENERGIE, ha="center",
            va="top", fontsize=9)
    ax.text(rmin + 0.06, 0.06, r"$r_\tx{min}$", ha="left", va="bottom")
    ax.text(rmax + 0.08, -0.07, r"$r_\tx{max}$", ha="left", va="top")
    physikachsen(ax, r"$r$", r"$E$", ursprung=True)
    ax.legend(loc="upper left", bbox_to_anchor=(1.08, 1.0), frameon=False,
              handlelength=2.2, labelspacing=0.9)
    speichern(fig, "veff")


def kegelschnitte():
    fig, ax = plt.subplots(figsize=(7.0 * CM, 5.4 * CM))
    p = 1.0
    farben = [(0.0, GESCHW, r"Kreis, $\varepsilon=0$"),
              (0.5, ORT, r"Ellipse, $0<\varepsilon<1$"),
              (1.0, DREH, r"Parabel, $\varepsilon=1$"),
              (1.6, KRAFT, r"Hyperbel, $\varepsilon>1$")]
    for eps, farbe, lab in farben:
        if eps < 1:
            phi = np.linspace(0, 2 * np.pi, 400)
        else:
            grenze = np.arccos(-1 / eps) - 1e-3
            phi = np.linspace(-grenze, grenze, 800)
        rr = p / (1 + eps * np.cos(phi))
        x, y = rr * np.cos(phi), rr * np.sin(phi)
        ok = (np.abs(y) < 2.6) & (x > -4.2)
        x, y = np.where(ok, x, np.nan), np.where(ok, y, np.nan)
        ax.plot(x, y, color=farbe, lw=1.3, label=lab)
    ax.plot([0], [0], "o", color=BESCHL, ms=6, zorder=5)
    ax.set_xlim(-4.2, 1.6)
    ax.set_ylim(-2.4, 2.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5), frameon=False,
              handlelength=1.8)
    speichern(fig, "kegelschnitte")


# --- Kapitel 6 -----------------------------------------------------------
def harm_naeherung():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5 * CM, 4.6 * CM),
                                 gridspec_kw=dict(width_ratios=[1, 1.35]))
    fig.subplots_adjust(wspace=0.6)
    # (a) Feder
    x = np.linspace(-1.75, 1.75, 200)
    a1.set_xlim(-2.0, 2.1)
    a1.set_ylim(-1.5, 2.2)
    a1.plot(x, 0.65 * x**2, color=ENERGIE)
    xf = np.linspace(-1.2, 1.3, 2)
    a1.plot(xf, -1.1 * xf, color=KRAFT)
    a1.text(-1.95, 2.0, r"$U = \tfrac12Dx^2$", color=ENERGIE, ha="right",
            va="center")
    a1.text(1.35, -1.25, r"$F = -Dx$", color=KRAFT, ha="left",
            va="center")
    a1.spines["left"].set_position(("data", 0))
    physikachsen(a1, r"$x$", r"$U,\,F$", ursprung=True)
    a1.set_title("(a) Feder", y=-0.2, fontsize=10)
    # (b) Molekülpotential (Morse)
    r = np.linspace(0.92, 5.3, 400)
    D, k, r0 = 1.3, 1.5, 1.6
    U = D * ((1 - np.exp(-k * (r - r0)))**2 - 1)
    a2.set_xlim(0, 5.7)
    a2.set_ylim(-1.55, 2.2)
    m = U <= 2.1
    a2.plot(r[m], U[m], color="black")
    rp = np.linspace(0.97, 2.25, 100)
    a2.plot(rp, -D + D * k**2 * (rp - r0)**2, color=ENERGIE, lw=1.1,
            ls=(0, (4, 2.5)))
    hilfslinie(a2, [r0, r0], [-D, 0])
    a2.text(r0, 0.14, r"$r_0$", ha="center", va="bottom")
    a2.text(2.3, 0.42, r"$\propto(r-r_0)^2$", color=ENERGIE, ha="left",
            va="center")
    physikachsen(a2, r"$r$", r"$U$", ursprung=True)
    a2.set_title(r"(b) Molekülpotential", y=-0.2, fontsize=10)
    # Molekül-Symbol: kreisrunde Atome, r = Kernabstand (Mitte zu Mitte)
    from matplotlib.patches import Ellipse
    bb = a2.get_position()
    fw, fh = fig.get_size_inches()
    sx = (5.7 - 0) / (bb.width * fw)      # Dateneinheiten pro Zoll in x
    sy = (2.2 + 1.55) / (bb.height * fh)  # Dateneinheiten pro Zoll in y
    ra = 0.17                              # Atomradius in x-Einheiten
    xa1, xa2, ya = 4.05, 4.95, 1.8
    for xa in (xa1, xa2):
        a2.add_patch(Ellipse((xa, ya), 2 * ra, 2 * ra * sy / sx, color=ORT,
                             alpha=0.75, lw=0))
        a2.plot([xa], [ya], "o", color="black", ms=1.6)
        hilfslinie(a2, [xa, xa], [ya, 1.28])
    doppelpfeil(a2, (xa1, 1.35), (xa2, 1.35), lw=0.6)
    a2.text(4.5, 1.25, r"$r$", ha="center", va="top")
    speichern(fig, "harm-naeherung")


def ho_loesung():
    fig, ax = plt.subplots(figsize=(10.0 * CM, 4.2 * CM))
    phi = 0.6
    t = np.linspace(0, 12.6, 600)
    ax.set_xlim(0, 13.5)
    ax.set_ylim(-1.35, 1.5)
    ax.plot(t, np.cos(t - phi), color=ORT)
    hilfslinie(ax, [0, 12.8], [1, 1])
    hilfslinie(ax, [0, 12.8], [-1, -1])
    ax.text(-0.15, 1, r"$A_0$", ha="right", va="center")
    ax.text(-0.15, -1, r"$-A_0$", ha="right", va="center")
    t1, t2 = phi, phi + 2 * np.pi
    hilfslinie(ax, [t1, t1], [1, 1.32])
    hilfslinie(ax, [t2, t2], [1, 1.32])
    doppelpfeil(ax, (t1, 1.22), (t2, 1.22))
    ax.text((t1 + t2) / 2, 1.27, r"$T = 2\pi/\omega_0$", ha="center",
            va="bottom")
    ax.plot([0], [np.cos(-phi)], "o", color="black", ms=3.5, zorder=5,
            clip_on=False)
    ax.text(0.18, np.cos(-phi) - 0.08, r"$x_0$", ha="left", va="top")
    physikachsen(ax, r"$t$", r"$x$", ursprung=True)
    speichern(fig, "ho-loesung")


def ho_energie():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(14.0 * CM, 4.4 * CM),
                                 gridspec_kw=dict(width_ratios=[1, 1.75]))
    fig.subplots_adjust(wspace=0.18)
    # links: Parabelpotential
    E, A = 1.8, np.sqrt(1.8 / 0.6)
    x = np.linspace(-1.95, 1.95, 200)
    a1.set_xlim(-2.3, 2.4)
    a1.set_ylim(0, 2.5)
    a1.plot(x, 0.6 * x**2, color=ORT)
    a1.plot([-2.0, 2.0], [E, E], color=ENERGIE, lw=1.2)
    a1.text(-1.45, E + 0.06, r"$E$", color=ENERGIE, ha="center",
            va="bottom")
    for s in (-1, 1):
        hilfslinie(a1, [s * A, s * A], [0, E])
    a1.text(-A, -0.08, r"$-A_0$", ha="center", va="top")
    a1.text(A, -0.08, r"$A_0$", ha="center", va="top")
    xp = 1.0
    a1.plot([xp, xp], [0, 0.6], color=ORT, lw=2.4, solid_capstyle="butt")
    a1.plot([xp, xp], [0.6, E], color=GESCHW, lw=2.4,
            solid_capstyle="butt")
    a1.text(xp - 0.16, 1.2, r"$E_\tx{kin}$", color=GESCHW, ha="right",
            va="center")
    a1.text(xp + 0.1, 0.3, r"$U$", color=ORT, ha="left", va="center")
    a1.text(xp, -0.08, r"$x$", ha="center", va="top")
    a1.text(2.05, 2.3, r"$U(x)$", color=ORT, ha="left", va="center")
    a1.spines["left"].set_position(("data", 0))
    physikachsen(a1, r"$x$", r"$E$")
    # rechts: Zeitverlauf
    t = np.linspace(0, 6.6, 400)
    a2.set_xlim(0, 7.3)
    a2.set_ylim(0, 2.5)
    a2.plot(t, E * np.cos(t)**2, color=ORT)
    a2.plot(t, E * np.sin(t)**2, color=GESCHW)
    a2.plot([0, 6.6], [E, E], color=ENERGIE, lw=1.2)
    hilfslinie(a2, [0, 6.6], [E / 2, E / 2])
    a2.text(6.7, E, r"$E$", color=ENERGIE, va="center", ha="left")
    a2.text(6.7, E / 2, r"$E/2$", color=HILF, va="center", ha="left")
    a2.text(0.35, 2.15, r"$U$", color=ORT, ha="center", va="center")
    a2.text(np.pi / 2, 2.15, r"$E_\tx{kin}$", color=GESCHW, ha="center",
            va="center")
    physikachsen(a2, r"$t$", r"$E$")
    speichern(fig, "ho-energie")


def schwingfall():
    fig, ax = plt.subplots(figsize=(10.0 * CM, 4.6 * CM))
    d, w = 0.18, 2.0
    t = np.linspace(0, 14, 1000)
    ax.set_xlim(0, 14.5)
    ax.set_ylim(-1.15, 1.25)
    ax.plot(t, np.exp(-d * t) * np.cos(w * t), color=ORT)
    for s in (1, -1):
        ax.plot(t, s * np.exp(-d * t), color=KRAFT, lw=0.9,
                ls=(0, (4, 2.5)))
    ax.text(7.6, 0.4, r"$\pm A_0\,e^{-\delta t}$", color=KRAFT, ha="left",
            va="bottom")
    tau = 1 / d
    hilfslinie(ax, [tau, tau], [-1.0, np.exp(-1)])
    hilfslinie(ax, [0, tau], [np.exp(-1), np.exp(-1)])
    ax.text(-0.15, np.exp(-1), r"$A_0/e$", ha="right", va="center")
    ax.text(-0.15, 1, r"$A_0$", ha="right", va="center")
    ax.text(tau, -1.05, r"$\tau_A = 1/\delta$", ha="center", va="top")
    physikachsen(ax, r"$t$", r"$x$", ursprung=True)
    speichern(fig, "schwingfall")


def daempfung():
    fig, ax = plt.subplots(figsize=(12.0 * CM, 5.4 * CM))
    t = np.linspace(0, 12.5, 800)
    # Schwingfall delta = 0.15 omega0, x(0)=1, xdot(0)=0
    d = 0.15
    w = np.sqrt(1 - d**2)
    x1 = np.exp(-d * t) * (np.cos(w * t) + d / w * np.sin(w * t))
    # Einhüllende des Schwingfalls: x1 = A0 e^{-dt} cos(wt - phi0),
    # A0 = x0 sqrt(1 + (d/w)^2)
    xhat = np.sqrt(1 + (d / w)**2)
    # aperiodischer Grenzfall
    x2 = (1 + t) * np.exp(-t)
    # Kriechfall delta = 2 omega0
    d3 = 2.0
    k = np.sqrt(d3**2 - 1)
    x3 = np.exp(-d3 * t) * ((1 + d3 / k) / 2 * np.exp(k * t)
                            + (1 - d3 / k) / 2 * np.exp(-k * t))
    ax.set_xlim(0, 12.8)
    ax.set_ylim(-1.1, 1.15)
    for s in (1, -1):
        ax.plot(t, s * xhat * np.exp(-d * t), color=HILF, lw=0.8,
                ls=DASH_HILF, zorder=1,
                label=r"Einhüllende $\pm A_0\,e^{-\delta t}$"
                if s == 1 else None)
    ax.plot(t, x1, color=ORT, label=r"Schwingfall, $\delta = 0.15\,\omega_0$")
    ax.plot(t, x2, color=KRAFT, ls=(0, (5, 2.5)),
            label=r"aperiodischer Grenzfall, $\delta=\omega_0$")
    ax.plot(t, x3, color=GESCHW, ls=(0, (1.2, 1.8)), lw=1.6,
            label=r"Kriechfall, $\delta = 2\,\omega_0$")
    physikachsen(ax, r"$\omega_0t$", r"$x/x_0$", ursprung=True)
    ax.set_yticks([-0.5, 0.5, 1])
    ax.set_yticklabels([r"$-0.5$", r"$0.5$", r"$1$"])
    ax.tick_params(axis="y", length=3, width=0.6, pad=2)
    h, l = ax.get_legend_handles_labels()
    reihenfolge = [1, 2, 3, 0]
    ax.legend([h[i] for i in reihenfolge], [l[i] for i in reihenfolge],
              loc="upper center", bbox_to_anchor=(0.5, -0.06), frameon=False,
              ncol=2, handlelength=2.6, columnspacing=1.6, labelspacing=0.5)
    speichern(fig, "daempfung")


def energie_gedaempft():
    fig, ax = plt.subplots(figsize=(10.0 * CM, 4.2 * CM))
    d = 0.1
    t = np.linspace(0, 19.5, 1500)
    x = np.exp(-d * t) * np.cos(t)
    v = np.exp(-d * t) * (-d * np.cos(t) - np.sin(t))
    E = 0.5 * (v**2 + x**2)
    ax.set_xlim(0, 20.5)
    ax.set_ylim(0, 0.58)
    ax.plot(t, E, color=ENERGIE)
    ax.plot(t, 0.5 * np.exp(-2 * d * t), color=KRAFT, lw=0.9,
            ls=(0, (4, 2.5)))
    ax.text(7.3, 0.22, r"$E_0\,e^{-2\delta t}$", color=KRAFT, ha="left",
            va="bottom")
    physikachsen(ax, r"$t$", r"$E$")
    speichern(fig, "energie-gedaempft")


def waagrechter_wurf():
    """Wurfparabeln y(x) = y0 - g x^2 / (2 v0x^2) für zwei Abwurfgeschwindigkeiten."""
    fig, ax = plt.subplots(figsize=(8.2 * CM, 4.6 * CM))
    y0 = 2.0
    for v, farbe, lab, dx in ((1.0, ORT, r"$v_{0,x}$", 0.0),
                             (1.6, ORT, r"$1.6\,v_{0,x}$", 0.0)):
        xl = v * np.sqrt(2 * y0)
        x = np.linspace(0, xl, 200)
        ax.plot(x, y0 - x**2 / (2 * v**2), color=farbe,
                lw=1.4 if v > 1 else 1.1, alpha=1 if v > 1 else 0.55)
        ax.annotate(lab, xy=(xl, 0), xytext=(7, 7), textcoords="offset points",
                    ha="left", va="bottom", color=farbe)
    # Geschwindigkeit an einem Bahnpunkt der flacheren Parabel (t = 1)
    v, t = 1.6, 1.0
    px, py = v * t, y0 - 0.5 * t**2
    k = 0.55
    pfeil = dict(arrowstyle="-|>", lw=1.0, mutation_scale=8,
                 shrinkA=0, shrinkB=0)
    ax.annotate("", xy=(px + k * v, py), xytext=(px, py),
                arrowprops=dict(pfeil, color=GESCHW, alpha=0.6))
    ax.annotate("", xy=(px + k * v, py - k * t), xytext=(px + k * v, py),
                arrowprops=dict(pfeil, color=GESCHW, alpha=0.6))
    ax.annotate("", xy=(px + k * v, py - k * t), xytext=(px, py),
                arrowprops=dict(pfeil, color=GESCHW, lw=1.3), zorder=6)
    ax.plot(px, py, "o", color="black", ms=2.5, zorder=5)
    ax.text(px + k * v / 2, py + 0.12, r"$v_x$", color=GESCHW,
            ha="center", va="bottom")
    ax.text(px + k * v + 0.1, py - k * t / 2, r"$v_y$", color=GESCHW,
            ha="left", va="center")
    ax.text(px + k * v / 2 - 0.12, py - k * t / 2 - 0.1, r"$\vec v$",
            color=GESCHW, ha="right", va="top")
    ax.set_xlim(0, 4.6)
    ax.set_ylim(0, 2.6)
    ax.set_aspect("equal")      # Bahn im Ortsraum: gleiche Skala in x und y
    physikachsen(ax, r"$x$", r"$y$")
    ax.annotate(r"$y_0$", xy=(0, y0), xytext=(-6, 0),
                textcoords="offset points", ha="right", va="center")
    ax.plot(0, y0, "o", color="black", ms=2.5, clip_on=False, zorder=5)
    speichern(fig, "waagrechter-wurf")


def kleinwinkel():
    """Kleinwinkelnäherung sin(phi) ~ phi."""
    fig, ax = plt.subplots(figsize=(7.0 * CM, 6.6 * CM))
    p = np.linspace(0, 1.75, 300)
    ax.plot(p, p, color=HILF, lw=1.1)
    ax.plot(p, np.sin(p), color=ORT)
    ax.set_xlim(0, 1.95)
    ax.set_ylim(0, 1.9)
    ax.set_aspect("equal")      # gleiche Skala: y = phi steigt unter 45 Grad
    physikachsen(ax, r"$\varphi$", r"$y$")
    hilfslinie(ax, [0, np.pi / 2], [1, 1])
    hilfslinie(ax, [np.pi / 2, np.pi / 2], [0, 1])
    ax.text(1.62, 1.75, r"$y = \varphi$", color=HILF, ha="right", va="center")
    ax.text(1.75, 0.86, r"$y = \sin\varphi$", color=ORT, ha="right",
            va="top")
    # Bereich, in dem die Näherung gut ist (Abweichung < 1 %)
    pg = 0.245
    ax.axvspan(0, pg, ymax=1.25 / 1.9, color=ORT, alpha=0.08, lw=0)
    hilfslinie(ax, [pg, pg], [0, 1.25])
    ax.text(pg + 0.05, 1.3, r"$\varphi \approx 14^\circ$:" "\n"
            r"Abweichung $1\,\%$", ha="left", va="bottom", fontsize=9,
            color=HILF)
    ax.set_xticks([0.5, 1, np.pi / 2])
    ax.set_xticklabels([r"$0.5$", r"$1$", r"$\pi/2$"])
    ax.set_yticks([0.5, 1, 1.5])
    ax.set_yticklabels([r"$0.5$", r"$1$", r"$1.5$"])
    ax.tick_params(length=3, width=0.6, pad=2)
    speichern(fig, "kleinwinkel")


# --- Anhang A ------------------------------------------------------------
def gradient():
    fig, ax = plt.subplots(figsize=(8.0 * CM, 5.6 * CM))

    def f(x, y):
        return (np.exp(-((x - 0.6) ** 2 + (y - 0.2) ** 2) / 1.6)
                + 0.55 * np.exp(-((x + 1.5) ** 2 + (y + 0.9) ** 2) / 0.7))

    x = np.linspace(-3.0, 3.0, 300)
    y = np.linspace(-2.1, 2.1, 220)
    X, Y = np.meshgrid(x, y)
    ax.contour(X, Y, f(X, Y), levels=np.linspace(0.08, 0.95, 9),
               colors=[ENERGIE], linewidths=0.7, zorder=1)
    h = 1e-4
    for xp in np.arange(-2.6, 2.7, 0.55):
        for yp in np.arange(-1.75, 1.8, 0.5):
            gx = (f(xp + h, yp) - f(xp - h, yp)) / (2 * h)
            gy = (f(xp, yp + h) - f(xp, yp - h)) / (2 * h)
            if np.hypot(gx, gy) < 0.2:
                continue
            if yp > 1.3 and (xp < -1.0 or xp > 2.0):
                continue  # Platz fuer die Beschriftungen
            k = 0.62
            ax.annotate("", xy=(xp + k * gx / 2, yp + k * gy / 2),
                        xytext=(xp - k * gx / 2, yp - k * gy / 2),
                        arrowprops=dict(arrowstyle="<|-", color=ORT, lw=0.8,
                                        shrinkA=0, shrinkB=0,
                                        mutation_scale=6), zorder=3)
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-2.1, 2.1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_linewidth(0.5)
        sp.set_color(HILF)
    ax.text(2.9, 1.95, r"$\vec\nabla f$", color=ORT, ha="right", va="top")
    ax.text(-2.9, 1.95, r"$f = \mathrm{const}$", color=ENERGIE, ha="left",
            va="top")
    speichern(fig, "gradient")


def barometrisch():
    fig, ax = plt.subplots(figsize=(9.0 * CM, 5.0 * CM))
    M, g, R, T0, G = 0.02896, 9.81, 8.314, 288.0, 6.5e-3
    y = np.linspace(0, 12e3, 400)
    p_iso = np.exp(-M * g * y / (R * T0))
    p_lin = (1 - G * y / T0) ** (M * g / (R * G))
    ax.plot(y / 1e3, p_iso, color=ORT, label=r"$T = \mathrm{const}$")
    ax.plot(y / 1e3, p_lin, color=KRAFT, ls=(0, (5, 2.5)),
            label=r"$T = T_0 - \Gamma y$")
    ax.set_xlim(0, 12.5)
    ax.set_ylim(0, 1.08)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(r"Höhe $y$ in km")
    ax.set_ylabel(r"$p/p_0$")
    ax.set_xticks([0, 2, 4, 6, 8, 10, 12])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.set_yticklabels([r"$0$", r"$0.25$", r"$0.5$", r"$0.75$", r"$1$"])
    ax.tick_params(length=3, width=0.6, pad=2)
    ax.legend(frameon=False, loc="upper right", handlelength=2.4)
    speichern(fig, "barometrisch")


def schwebung():
    fig, axs = plt.subplots(2, 1, figsize=(12.0 * CM, 5.6 * CM), sharex=True)
    w0, w1 = 1.0, 1.1
    t = np.linspace(0, 130, 4000)
    lang = (w1 - w0) / 2
    mitte = (w1 + w0) / 2
    p1 = np.cos(lang * t) * np.cos(mitte * t)
    p2 = np.sin(lang * t) * np.sin(mitte * t)
    for ax, ph, hue, lab, sign in ((axs[0], p1, ORT, r"$\varphi_1/\varphi_0$",
                                   np.cos),
                                  (axs[1], p2, KRAFT,
                                   r"$\varphi_2/\varphi_0$", np.sin)):
        for sgn in (1, -1):
            ax.plot(t, sgn * sign(lang * t), color=HILF, lw=0.7,
                    ls=DASH_HILF, zorder=1)
        ax.plot(t, ph, color=hue, lw=0.9, zorder=2)
        ax.set_ylim(-1.15, 1.15)
        ax.set_xlim(0, 130)
        ax.set_yticks([-1, 0, 1])
        ax.set_yticklabels([r"$-1$", r"$0$", r"$1$"])
        ax.set_ylabel(lab)
        ax.tick_params(length=3, width=0.6, pad=2)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.axhline(0, color="black", lw=0.5, zorder=0)
    axs[1].set_xlabel(r"$\omega_0 t$")
    axs[1].set_xticks([0, 20, 40, 60, 80, 100, 120])
    axs[1].set_xticklabels([f"${k}$" for k in (0, 20, 40, 60, 80, 100,
                                                 120)])
    fig.align_ylabels(axs)
    speichern(fig, "schwebung")


def _achsen_skala(ax):
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(length=3, width=0.6, pad=2)


def resonanz():
    fig, axs = plt.subplots(1, 2, figsize=(13.0 * CM, 5.4 * CM))
    eta = np.linspace(0.0, 2.0, 800)
    xis = (0.1, 0.2, 0.4, 0.8)
    farben = (KRAFT, BESCHL, GESCHW, ORT)
    for xi, f in zip(xis, farben):
        A = 1 / np.sqrt((1 - eta**2)**2 + 4 * xi**2 * eta**2)
        ph = np.arctan2(-2 * xi * eta, 1 - eta**2)
        axs[0].plot(eta, A, color=f, lw=1.1, label=rf"$\xi = {xi}$")
        axs[1].plot(eta, ph, color=f, lw=1.1)
        if xi < 1 / np.sqrt(2):
            er = np.sqrt(1 - 2 * xi**2)
            Ar = 1 / np.sqrt((1 - er**2)**2 + 4 * xi**2 * er**2)
            if Ar < 5.3:
                axs[0].plot([er], [Ar], "o", color=f, ms=2.8, zorder=5)
    ax = axs[0]
    ax.set_xlim(0, 2.0)
    ax.set_ylim(0, 5.6)
    ax.axvline(1, color=HILF, lw=LW_HILF, ls=DASH_HILF, zorder=0)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_xticklabels([r"$0$", r"$0.5$", r"$1$", r"$1.5$", r"$2$"])
    ax.set_yticks([0, 1, 2, 3, 4, 5])
    ax.set_yticklabels([rf"${k}$" for k in range(6)])
    ax.set_xlabel(r"$\eta = \Omega/\omega_0$")
    ax.set_ylabel(r"$A_\mathrm{os}\,D/F_0$")
    ax.text(0.02, 1.0, "(a)", transform=ax.transAxes, va="top")
    _achsen_skala(ax)
    ax = axs[1]
    ax.set_xlim(0, 2.0)
    ax.set_ylim(-np.pi - 0.15, 0.15)
    ax.axvline(1, color=HILF, lw=LW_HILF, ls=DASH_HILF, zorder=0)
    ax.axhline(-np.pi / 2, color=HILF, lw=LW_HILF, ls=DASH_HILF, zorder=0)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_xticklabels([r"$0$", r"$0.5$", r"$1$", r"$1.5$", r"$2$"])
    ax.set_yticks([0, -np.pi / 2, -np.pi])
    ax.set_yticklabels([r"$0$", r"$-\pi/2$", r"$-\pi$"])
    ax.set_xlabel(r"$\eta = \Omega/\omega_0$")
    ax.set_ylabel(r"$\varphi_0$")
    ax.text(0.97, 1.0, "(b)", transform=ax.transAxes, va="top", ha="right")
    _achsen_skala(ax)
    fig.tight_layout(w_pad=2.0, rect=(0, 0, 1, 0.88))
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", bbox_to_anchor=(0.5, 1.0),
               frameon=False, ncol=4, handlelength=1.8, columnspacing=1.6)
    speichern(fig, "resonanz")


def leistung_resonanz():
    fig, ax = plt.subplots(figsize=(9.0 * CM, 4.8 * CM))
    xi = 0.4
    eta = np.linspace(0.0, 2.2, 800)
    N = (1 - eta**2)**2 + 4 * xi**2 * eta**2
    A = 1 / np.sqrt(N)
    P = eta**2 / N
    er = np.sqrt(1 - 2 * xi**2)
    Amax = 1 / np.sqrt((1 - er**2)**2 + 4 * xi**2 * er**2)
    Pmax = 1 / (4 * xi**2)
    ax.plot(eta, A / Amax, color=ORT, lw=1.1,
            label=r"Amplitude $A_\mathrm{os}$")
    ax.plot(eta, P / Pmax, color=ENERGIE, lw=1.1, ls=(0, (5, 2.5)),
            label=r"Leistung $\langle P_\mathrm{ext}\rangle$")
    for x0, f in ((er, ORT), (1.0, ENERGIE)):
        ax.plot([x0, x0], [0, 1], color=f, lw=LW_HILF, ls=DASH_HILF,
                zorder=0)
    ax.set_xlim(0, 2.2)
    ax.set_ylim(0, 1.18)
    ax.set_xticks([0, er, 1, 2])
    ax.set_xticklabels([r"$0$", r"$\eta_\mathrm{res}$", r"$1$", r"$2$"])
    ax.set_yticks([0, 0.5, 1])
    ax.set_yticklabels([r"$0$", r"$0.5$", r"$1$"])
    ax.set_xlabel(r"$\eta = \Omega/\omega_0$")
    ax.set_ylabel(r"bezogen auf Maximum")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), frameon=False,
              ncol=2, handlelength=2.4, columnspacing=1.6)
    _achsen_skala(ax)
    speichern(fig, "leistung-resonanz")


def dgl_erste_ordnung():
    fig, ax = plt.subplots(figsize=(9.0 * CM, 5.2 * CM))
    x = np.linspace(-1.5, 0.75, 600)
    C = 0.05
    yh = C * np.exp(5 * x)
    yp = -(25 * x**2 + 10 * x + 2) / 125
    ax.plot(x, yh, color=GESCHW, lw=1.1, ls=(0, (5, 2.5)),
            label=r"$y_\mathrm{h} = \tilde C e^{5x}$, $\tilde C = 0.05$")
    ax.plot(x, yp, color=ORT, lw=1.1, ls=(0, (1.2, 1.8)),
            label=r"$y_\mathrm{p} = -\frac{1}{125}(25x^2+10x+2)$")
    ax.plot(x, yh + yp, color=KRAFT, lw=1.3, label=r"$y = y_\mathrm{h}+y_\mathrm{p}$")
    ax.set_xlim(-1.5, 0.75)
    ax.set_ylim(-0.75, 1.6)
    ax.axhline(0, color="black", lw=0.5, zorder=0)
    ax.set_xticks([-1.5, -1, -0.5, 0, 0.5])
    ax.set_xticklabels([r"$-1.5$", r"$-1$", r"$-0.5$", r"$0$", r"$0.5$"])
    ax.set_yticks([-0.5, 0, 0.5, 1, 1.5])
    ax.set_yticklabels([r"$-0.5$", r"$0$", r"$0.5$", r"$1$", r"$1.5$"])
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    ax.legend(loc="upper left", frameon=False, handlelength=2.4,
              labelspacing=0.35)
    _achsen_skala(ax)
    speichern(fig, "dgl-erste-ordnung")


def pendel_angetrieben():
    fig, axs = plt.subplots(2, 1, figsize=(12.0 * CM, 6.6 * CM), sharex=True)
    rho, w, eps, ph0 = 1.5, 1.0, 1.0, 0.5
    k = np.sqrt(rho**2 - w**2)
    t = np.linspace(0, 20, 1500)
    for ax, Om, tit in ((axs[0], 2.0, r"$\Omega = 2\omega$"),
                        (axs[1], 1.0, r"$\Omega = \omega$")):
        N = (Om**2 - w**2)**2 + (2 * rho * Om)**2
        a = eps * (w**2 - Om**2) / N
        b = -eps * 2 * rho * Om / N
        php = a * np.sin(Om * t) + b * np.cos(Om * t)
        p0, v0 = b, a * Om
        # phi_h = e^{-rho t}(A e^{kt} + B e^{-kt})
        M = np.array([[1, 1], [-rho + k, -rho - k]])
        A, B = np.linalg.solve(M, [ph0 - p0, -v0])
        phh = np.exp(-rho * t) * (A * np.exp(k * t) + B * np.exp(-k * t))
        ax.plot(t, phh, color=GESCHW, lw=1.0, ls=(0, (5, 2.5)),
                label=r"$\varphi_\mathrm{h}$")
        ax.plot(t, php, color=ORT, lw=1.0, ls=(0, (1.2, 1.8)),
                label=r"$\varphi_\mathrm{p}$")
        ax.plot(t, phh + php, color=KRAFT, lw=1.2,
                label=r"$\varphi = \varphi_\mathrm{h} + \varphi_\mathrm{p}$")
        ax.axhline(0, color="black", lw=0.5, zorder=0)
        ax.set_xlim(0, 20)
        ax.set_ylim(-0.45, 0.92)
        ax.set_yticks([-0.25, 0, 0.25, 0.5])
        ax.set_yticklabels([r"$-0.25$", r"$0$", r"$0.25$", r"$0.5$"])
        ax.set_ylabel(r"$\varphi$")
        ax.text(0.99, 0.97, tit, transform=ax.transAxes, ha="right",
                va="top")
        _achsen_skala(ax)
    axs[0].legend(loc="upper center", bbox_to_anchor=(0.5, 1.32),
                  frameon=False, ncol=3, handlelength=2.4,
                  columnspacing=1.4)
    axs[1].set_xlabel(r"$t$ in s")
    axs[1].set_xticks([0, 5, 10, 15, 20])
    axs[1].set_xticklabels([rf"${v}$" for v in (0, 5, 10, 15, 20)])
    fig.align_ylabels(axs)
    speichern(fig, "pendel-angetrieben")


def komplexe_ebene():
    fig, ax = plt.subplots(figsize=(7.0 * CM, 6.2 * CM))
    z = 1.3 * np.exp(1j * np.radians(25))
    wv = 1.6 * np.exp(1j * np.radians(70))
    zw = z * wv
    zq = np.conj(z)

    def zeiger(c, farbe):
        ax.annotate("", xy=(c.real, c.imag), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=farbe, lw=1.1,
                                    shrinkA=0, shrinkB=0, mutation_scale=8))

    zeiger(z, KRAFT)
    zeiger(wv, GESCHW)
    zeiger(zw, ORT)
    zeiger(zq, mische_hell(KRAFT))
    ax.text(z.real + 0.08, z.imag + 0.02, r"$z$", color=KRAFT, va="center")
    ax.text(wv.real + 0.1, wv.imag, r"$w$", color=GESCHW, va="center")
    ax.text(zw.real - 0.2, zw.imag + 0.02, r"$z\,w$", color=ORT, va="center",
            ha="right")
    ax.text(zq.real + 0.08, zq.imag - 0.02, r"$\bar z$",
            color=mische_hell(KRAFT), va="center")
    th = np.linspace(0, np.radians(25), 40)
    ax.plot(0.55 * np.cos(th), 0.55 * np.sin(th), color=KRAFT, lw=0.7)
    ax.text(0.62 * np.cos(np.radians(12)), 0.62 * np.sin(np.radians(12)),
            r"$\varphi_z$", color=KRAFT, va="center", fontsize=8)
    th = np.linspace(0, -np.radians(25), 40)
    ax.plot(0.55 * np.cos(th), 0.55 * np.sin(th), color=mische_hell(KRAFT),
            lw=0.7)
    ax.text(0.68 * np.cos(np.radians(-12)), 0.68 * np.sin(np.radians(-12)),
            r"$-\varphi_z$", color=mische_hell(KRAFT), va="center",
            fontsize=8)
    th = np.linspace(0, np.radians(95), 60)
    ax.plot(0.95 * np.cos(th), 0.95 * np.sin(th), color=ORT, lw=0.7)
    ax.text(-0.3, 1.0, r"$\varphi_z+\varphi_w$", color=ORT, ha="right",
            va="bottom", fontsize=8)
    ax.set_xlim(-1.9, 2.1)
    ax.set_ylim(-1.0, 2.6)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_position(("data", 0))
        ax.spines[sp].set_linewidth(0.6)
        ax.spines[sp].set_zorder(0.5)
    ax.text(2.1, 0.08, r"$\mathrm{Re}$", ha="right", va="bottom")
    ax.text(0.08, 2.6, r"$\mathrm{Im}$", ha="left", va="top")
    ax.tick_params(length=3, width=0.6, pad=2)
    speichern(fig, "komplexe-ebene")


# --- Kapitel 6.4: Überlagerung -------------------------------------------
def ueberlagerung():
    fig, axs = plt.subplots(1, 2, figsize=(13.0 * CM, 4.6 * CM),
                            sharey=True)
    t = np.linspace(0, 4 * np.pi, 1200)
    A1, A2 = 1.0, 0.6
    for ax, dphi, titel, Aerg in (
            (axs[0], 0.0, r"(a) gleichphasig, $\varphi_2 = \varphi_1$",
             r"$A = A_1 + A_2$"),
            (axs[1], np.pi, r"(b) gegenphasig, $\varphi_2 = \varphi_1 + \pi$",
             r"$A = \abs{A_1 - A_2}$")):
        x1 = A1 * np.cos(t)
        x2 = A2 * np.cos(t + dphi)
        ax.plot(t, x1, color=KRAFT, lw=0.9, label=r"$x_1$")
        ax.plot(t, x2, color=GESCHW, lw=0.9, label=r"$x_2$")
        ax.plot(t, x1 + x2, color=ORT, lw=1.5, label=r"$x = x_1 + x_2$")
        ax.axhline(0, color="black", lw=0.5, zorder=0)
        ax.set_xlim(0, 4 * np.pi)
        ax.set_ylim(-1.75, 2.05)
        ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi])
        ax.set_xticklabels([r"$0$", r"$\pi$", r"$2\pi$", r"$3\pi$",
                            r"$4\pi$"])
        ax.set_xlabel(r"$\omega t$")
        ax.text(0.5, 1.0, titel, transform=ax.transAxes, ha="center",
                va="bottom")
        _achsen_skala(ax)
    axs[0].set_yticks([-1.6, -1, 0, 1, 1.6])
    axs[0].set_yticklabels([r"$-1.6$", r"$-1$", r"$0$", r"$1$",
                            r"$1.6$"])
    axs[0].set_ylabel(r"$x/A_1$")
    fig.tight_layout(w_pad=1.5, rect=(0, 0, 1, 0.86))
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", bbox_to_anchor=(0.5, 1.0),
               frameon=False, ncol=3, handlelength=1.8, columnspacing=1.6)
    speichern(fig, "ueberlagerung")


def schwebung_frequenzen():
    fig, axs = plt.subplots(2, 1, figsize=(12.0 * CM, 6.2 * CM),
                            sharex=True)
    w1, w2 = 1.0, 1.1
    t = np.linspace(0, 130, 4000)
    x1, x2 = np.cos(w1 * t), np.cos(w2 * t)
    ax = axs[0]
    ax.plot(t, x1 + 1.3, color=KRAFT, lw=0.8)
    ax.plot(t, x2 - 1.3, color=GESCHW, lw=0.8)
    ax.set_ylim(-2.45, 2.75)
    ax.set_yticks([1.3, -1.3])
    ax.set_yticklabels([r"$x_1$", r"$x_2$"])
    ax.text(0.0, 1.02, r"(a) Einzelschwingungen, $\omega_2 = 1.1\,\omega_1$",
            transform=ax.transAxes, ha="left", va="bottom")
    ax = axs[1]
    env = 2 * np.cos((w2 - w1) / 2 * t)
    for sg in (1, -1):
        ax.plot(t, sg * env, color=HILF, lw=0.8, ls=DASH_HILF, zorder=1)
    ax.plot(t, x1 + x2, color=ORT, lw=0.9, zorder=2)
    ax.axhline(0, color="black", lw=0.5, zorder=0)
    ax.set_ylim(-2.3, 2.3)
    ax.set_yticks([-2, 0, 2])
    ax.set_yticklabels([r"$-2A$", r"$0$", r"$2A$"])
    ax.text(0.0, 1.02, r"(b) Summe $x = x_1 + x_2$ mit Einhüllender "
            r"$\pm 2A\cos\bigl(\tfrac{\omega_2-\omega_1}{2}t\bigr)$",
            transform=ax.transAxes, ha="left", va="bottom")
    ax.set_xlim(0, 130)
    ax.set_xlabel(r"$\omega_1 t$")
    ax.set_xticks([0, 20, 40, 60, 80, 100, 120])
    ax.set_xticklabels([f"${k}$" for k in (0, 20, 40, 60, 80, 100, 120)])
    for ax in axs:
        _achsen_skala(ax)
    axs[0].tick_params(axis="y", length=0)
    fig.tight_layout(h_pad=1.2)
    speichern(fig, "schwebung-frequenzen")


# --- Kapitel 7 -----------------------------------------------------------
def gasthermometer():
    """Gasthermometer bei konstantem Volumen: p(Celsius-Temperatur) für
    drei Gasmengen, extrapoliert auf p = 0 bei -273.15 C."""
    fig, ax = plt.subplots(figsize=(9.0 * CM, 5.0 * CM))
    T0 = 273.15
    th_mess = np.linspace(-20, 120, 50)
    th_ext = np.linspace(-T0, -20, 50)
    for p0, farbe in ((1.0, ORT), (0.7, GESCHW), (0.4, BESCHL)):
        ax.plot(th_mess, p0 * (th_mess + T0) / T0, color=farbe)
        ax.plot(th_ext, p0 * (th_ext + T0) / T0, color=farbe, lw=0.8,
                ls=(0, (3, 2)))
    ax.plot([-T0], [0], "o", color="black", ms=3.5, zorder=5)
    ax.annotate(r"$p\to0$ bei $-273.15\,^\circ\mathrm C$", xy=(-T0, 0),
                xytext=(-262, 1.25), textcoords="data", ha="left",
                arrowprops=dict(arrowstyle="-|>", color="black", lw=0.6,
                                shrinkA=2, shrinkB=3, mutation_scale=7))
    ax.set_xlim(-290, 140)
    ax.set_ylim(0, 1.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(r"Temperatur $\vartheta$ in $^\circ\mathrm C$")
    ax.set_ylabel(r"$p/p_{0}$")
    ax.set_xticks([-273.15, -200, -100, 0, 100])
    ax.set_xticklabels([r"", r"$-200$", r"$-100$", r"$0$", r"$100$"])
    ax.set_yticks([0, 0.5, 1, 1.5])
    ax.set_yticklabels([r"$0$", r"$0.5$", r"$1$", r"$1.5$"])
    ax.tick_params(length=3, width=0.6, pad=2)
    ax.axvspan(-20, 120, color=HILF, alpha=0.12, lw=0)
    ax.text(50, 0.12, r"Messbereich", ha="center", va="bottom", color=HILF)
    speichern(fig, "gasthermometer")


def waermekapazitaet_n2():
    """Molare Wärmekapazität C_V von N2: Translation + Rotation (5/2 R),
    Schwingung im Modell des harmonischen Oszillators zugeschaltet."""
    fig, ax = plt.subplots(figsize=(9.0 * CM, 5.2 * CM))
    R, th = 8.314, 3390.0
    T = np.linspace(100, 3000, 400)
    x = th / T
    cv = 2.5 * R + R * x**2 * np.exp(x) / (np.exp(x) - 1) ** 2
    ax.plot(T, cv, color=ENERGIE)
    for y, lab in ((2.5 * R, r"$\tfrac52R$"), (3.5 * R, r"$\tfrac72R$")):
        hilfslinie(ax, [0, 3000], [y, y])
        ax.text(3050, y, lab, va="center", ha="left")
    ax.text(250, 2.5 * R + 0.8, r"Translation $+$ Rotation", va="bottom")
    ax.text(1700, 3.5 * R - 3.6, r"$+$ Schwingung", va="top")
    ax.set_xlim(0, 3000)
    ax.set_ylim(15, 32)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(r"$T$ in K")
    ax.set_ylabel(r"$C_{V,\mathrm{mol}}$ in J/(mol\,K)")
    ax.set_xticks([0, 1000, 2000, 3000])
    ax.set_yticks([15, 20, 25, 30])
    ax.tick_params(length=3, width=0.6, pad=2)
    speichern(fig, "waermekapazitaet-n2")


def pfeil_auf_kurve(ax, x, y, i, farbe, ms=7):
    """Richtungspfeil auf einer Kurve am Index i."""
    ax.annotate("", xy=(x[i + 1], y[i + 1]), xytext=(x[i - 1], y[i - 1]),
                arrowprops=dict(arrowstyle="-|>", color=farbe, lw=0.9,
                                shrinkA=0, shrinkB=0, mutation_scale=ms))


def zustandsaenderungen():
    """pV-Diagramme: (a) isobar und isochor vom selben Startpunkt,
    (b) Isotherme und Adiabate (kappa = 1.4) durch denselben Punkt.
    Farben wie in der Zustandsfläche: Isotherme blau, Isochore grün;
    Isobare orange, Adiabate rot."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.5 * CM, 4.8 * CM))
    fig.subplots_adjust(wspace=0.55)
    # (a)
    V1, p1, V2, p2 = 1.0, 1.0, 2.3, 2.0
    a1.set_xlim(0, 3.0)
    a1.set_ylim(0, 2.6)
    a1.plot([V1, V2], [p1, p1], color=BESCHL, lw=1.3)
    a1.plot([V1, V1], [p1, p2], color=GESCHW, lw=1.3)
    pfeil_auf_kurve(a1, np.linspace(V1, V2, 50), np.full(50, p1), 30, BESCHL)
    pfeil_auf_kurve(a1, np.full(50, V1), np.linspace(p1, p2, 50), 30,
                    GESCHW)
    a1.plot([V1], [p1], "o", color="black", ms=3)
    a1.text(1.65, p1 + 0.1, "isobar", color=BESCHL, ha="center", va="bottom")
    a1.text(V1 + 0.1, 1.55, "isochor", color=GESCHW, ha="left",
            va="center")
    a1.text(V1 + 0.08, p1 - 0.1, "Start", ha="left", va="top",
            fontsize=8)
    for V, lab in ((V1, r"$V_1$"), (V2, r"$V_2$")):
        hilfslinie(a1, [V, V], [0, p1])
        a1.text(V, -0.1, lab, ha="center", va="top")
    for p, lab in ((p1, r"$p_1$"), (p2, r"$p_2$")):
        hilfslinie(a1, [0, V1], [p, p])
        a1.text(-0.08, p, lab, ha="right", va="center")
    physikachsen(a1, r"$V$", r"$p$")
    a1.set_title(r"(a) isobar und isochor", y=-0.32, fontsize=10)
    # (b)
    k = 1.4
    V = np.linspace(1.0, 2.8, 200)
    a2.set_xlim(0, 3.2)
    a2.set_ylim(0, 2.6)
    p0 = 2.2
    a2.plot(V, p0 / V, color=ORT, lw=1.3)
    a2.plot(V, p0 / V**k, color=KRAFT, lw=1.3)
    a2.plot([1.0], [p0], "o", color="black", ms=3)
    a2.text(2.85, p0 / 2.8, r"Isotherme $pV = \mathrm{const}$",
            color=ORT, ha="left", va="bottom", fontsize=8)
    a2.text(2.85, p0 / 2.8**k, r"Adiabate $pV^\kappa = \mathrm{const}$",
            color=KRAFT, ha="left", va="top", fontsize=8)
    for Vx, lab in ((1.0, r"$V_1$"), (2.8, r"$V_2$")):
        hilfslinie(a2, [Vx, Vx], [0, p0 / Vx])
        a2.text(Vx, -0.1, lab, ha="center", va="top")
    hilfslinie(a2, [0, 1.0], [p0, p0])
    a2.text(-0.08, p0, r"$p_1$", ha="right", va="center")
    physikachsen(a2, r"$V$", r"$p$")
    a2.set_title(r"(b) isotherm und adiabatisch", y=-0.32, fontsize=10)
    speichern(fig, "zustandsaenderungen")


def kreisprozess():
    """Rechtsläufiger Kreisprozess im pV-Diagramm; umlaufene Fläche =
    abgegebene Nettoarbeit."""
    fig, ax = plt.subplots(figsize=(7.5 * CM, 5.0 * CM))
    t = np.linspace(0, 2 * np.pi, 400)
    Vc, pc = 2.0, 1.5
    V = Vc + 0.95 * np.cos(t) + 0.15 * np.cos(2 * t)
    p = pc + 0.75 * np.sin(t) * (1 - 0.25 * np.cos(t))
    # rechtsläufig: t rückwärts
    V, p = V[::-1], p[::-1]
    ax.fill(V, p, color=ORT, alpha=0.14, lw=0)
    ax.plot(V, p, color=ORT, lw=1.3)
    for i in (50, 150, 250, 350):
        pfeil_auf_kurve(ax, V, p, i, ORT)
    ax.text(Vc, pc, r"$\oint p\,\mathrm{d}V > 0$", ha="center",
            va="center", color=ORT)
    ax.set_xlim(0, 3.6)
    ax.set_ylim(0, 2.6)
    physikachsen(ax, r"$V$", r"$p$")
    speichern(fig, "kreisprozess")


def zustandsflaeche():
    """(a) Zustandsfläche p(V, T) = nu R T / V des idealen Gases im
    (V, T, p)-Raum mit Isothermen und Isochoren und einem Prozess 1-2-3
    (isotherme Expansion, isochore Abkühlung); (b), (c) seine Projektionen
    in die pV- und die pT-Ebene."""
    from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
    import matplotlib.patheffects as pe
    halo = [pe.withStroke(linewidth=2.2, foreground="white")]
    fig = plt.figure(figsize=(15.0 * CM, 6.0 * CM))
    ax = fig.add_axes([0.0, 0.0, 0.44, 1.0], projection="3d")
    ax.view_init(elev=22, azim=-58)
    Vmin, Vmax, Tmin, Tmax = 0.8, 4.0, 0.6, 3.0
    pmax = 2.6

    def p(V, T):
        return T / V

    V = np.linspace(Vmin, Vmax, 60)
    T = np.linspace(Tmin, Tmax, 60)
    VV, TT = np.meshgrid(V, T)
    PP = np.minimum(p(VV, TT), pmax)
    ax.plot_surface(VV, TT, PP, color=mische_hell(ORT, 0.75), alpha=0.55,
                    lw=0, antialiased=True, shade=False)
    for Tk in np.linspace(Tmin, Tmax, 7):
        Vk = np.linspace(max(Vmin, Tk / pmax), Vmax, 80)
        ax.plot(Vk, np.full_like(Vk, Tk), p(Vk, Tk), color=ORT, lw=0.5)
    for Vk in np.linspace(Vmin, Vmax, 7):
        Tk = np.linspace(Tmin, min(Tmax, pmax * Vk), 80)
        ax.plot(np.full_like(Tk, Vk), Tk, p(Vk, Tk), color=GESCHW, lw=0.5)
    T1, V1, V2, T3 = 2.4, 1.4, 2.4, 1.4
    Va = np.linspace(V1, V2, 40)
    Tb = np.linspace(T1, T3, 40)
    bahnV = np.concatenate([Va, np.full_like(Tb, V2)])
    bahnT = np.concatenate([np.full_like(Va, T1), Tb])
    bahnp = p(bahnV, bahnT)
    ax.plot(bahnV, bahnT, bahnp, color=KRAFT, lw=1.7, zorder=10)
    punkte = (((V1, T1), "1"), ((V2, T1), "2"), ((V2, T3), "3"))
    for (Vx, Tx), lab in punkte:
        ax.scatter([Vx], [Tx], [p(Vx, Tx)], color="black", s=6,
                   depthshade=False, zorder=11)
        ax.text(Vx + 0.12, Tx, p(Vx, Tx) + 0.12, lab, ha="left",
                va="bottom", fontsize=9, zorder=12, path_effects=halo)
    ax.set_xlim(0, Vmax)
    ax.set_ylim(0, Tmax)
    ax.set_zlim(0, pmax)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_zticks([])
    ax.set_xlabel(r"$V$", labelpad=-12)
    ax.set_ylabel(r"$T$", labelpad=-12)
    ax.set_zlabel(r"$p$", labelpad=-12)
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.pane.set_facecolor((1, 1, 1, 0))
        a.pane.set_edgecolor(HILF)
        a._axinfo["grid"]["linewidth"] = 0
    ax.set_box_aspect((1.25, 1.0, 0.85))
    fig.text(0.22, 0.0, r"(a) Zustandsfläche", ha="center", va="top")
    # (b) pV-Projektion
    b = fig.add_axes([0.52, 0.16, 0.2, 0.7])
    Vs = np.linspace(0.9, 3.2, 100)
    for Tk, f in ((T1, 1.0), (T3, 1.0)):
        b.plot(Vs, Tk / Vs, color=ORT, lw=0.6, ls=DASH_HILF)
    b.plot(bahnV, bahnp, color=KRAFT, lw=1.4)
    pfeil_auf_kurve(b, Va, p(Va, T1), 20, KRAFT)
    pfeil_auf_kurve(b, np.full_like(Tb, V2), p(V2, Tb), 20, KRAFT)
    for (Vx, Tx), lab in punkte:
        b.plot([Vx], [p(Vx, Tx)], "o", color="black", ms=2.5)
        b.annotate(lab, (Vx, p(Vx, Tx)), xytext=(4, 3),
                   textcoords="offset points", ha="left", va="bottom",
                   fontsize=9)
    b.set_xlim(0, 3.4)
    b.set_ylim(0, 2.3)
    physikachsen(b, r"$V$", r"$p$")
    fig.text(0.62, 0.0, r"(b) $pV$-Ebene", ha="center", va="top")
    # (c) pT-Projektion
    c = fig.add_axes([0.8, 0.16, 0.2, 0.7])
    Ts = np.linspace(0, 3.0, 50)
    for Vk in (V1, V2):
        c.plot(Ts, Ts / Vk, color=GESCHW, lw=0.6, ls=DASH_HILF)
    c.plot(bahnT, bahnp, color=KRAFT, lw=1.4)
    pfeil_auf_kurve(c, np.full_like(Va, T1), p(Va, T1), 20, KRAFT)
    pfeil_auf_kurve(c, Tb, p(V2, Tb), 20, KRAFT)
    for (Vx, Tx), lab in punkte:
        c.plot([Tx], [p(Vx, Tx)], "o", color="black", ms=2.5)
        c.annotate(lab, (Tx, p(Vx, Tx)), xytext=(5, 0),
                   textcoords="offset points", ha="left", va="center",
                   fontsize=9)
    c.set_xlim(0, 3.0)
    c.set_ylim(0, 2.3)
    physikachsen(c, r"$T$", r"$p$")
    fig.text(0.9, 0.0, r"(c) $pT$-Ebene", ha="center", va="top")
    speichern(fig, "zustandsflaeche")


def _kreis_pfeile(ax, V, p, farbe, idx=(0.5,)):
    for f in idx:
        i = int(f * (len(V) - 1))
        i = min(max(i, 1), len(V) - 2)
        pfeil_auf_kurve(ax, V, p, i, farbe)


def stirling():
    """Idealisierter Stirling-Prozess im pV-Diagramm: zwei Isothermen und
    zwei Isochoren, rechtsläufig (Wärmekraftmaschine)."""
    fig, ax = plt.subplots(figsize=(8.0 * CM, 5.6 * CM))
    Th, Tk, V1, V2 = 2.2, 1.1, 1.0, 2.4
    Va = np.linspace(V1, V2, 200)
    ax.fill(np.concatenate([Va, Va[::-1]]),
            np.concatenate([Th / Va, Tk / Va[::-1]]), color=ORT, alpha=0.14,
            lw=0)
    ax.plot(Va, Th / Va, color=KRAFT, lw=1.3)
    ax.plot(Va, Tk / Va, color=ORT, lw=1.3)
    ax.plot([V2, V2], [Tk / V2, Th / V2], color=HILF, lw=1.3)
    ax.plot([V1, V1], [Tk / V1, Th / V1], color=HILF, lw=1.3)
    _kreis_pfeile(ax, Va, Th / Va, KRAFT)
    _kreis_pfeile(ax, Va[::-1], Tk / Va[::-1], ORT)
    n = 50
    pfeil_auf_kurve(ax, np.full(n, V2), np.linspace(Th / V2, Tk / V2, n),
                    25, HILF)
    pfeil_auf_kurve(ax, np.full(n, V1), np.linspace(Tk / V1, Th / V1, n),
                    25, HILF)
    pts = {"1": (V1, Th / V1), "2": (V2, Th / V2), "3": (V2, Tk / V2),
           "4": (V1, Tk / V1)}
    off = {"1": (-6, 4, "right", "bottom"), "2": (5, 3, "left", "bottom"),
           "3": (5, -3, "left", "top"), "4": (-6, -3, "right", "top")}
    for k, (x, y) in pts.items():
        ax.plot([x], [y], "o", color="black", ms=3)
        dx, dy, ha, va = off[k]
        ax.annotate(k, (x, y), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, va=va)
    ax.text(1.75, Th / 1.75 + 0.12, r"$T_\mathrm{h}$", color=KRAFT,
            ha="left", va="bottom")
    ax.text(1.75, Tk / 1.75 - 0.12, r"$T_\mathrm{k}$", color=ORT,
            ha="right", va="top")
    ax.text(V2 + 0.1, (Th + Tk) / 2 / V2, r"isochor", color=HILF,
            ha="left", va="center", fontsize=8)
    ax.text(V1 - 0.1, (Th + Tk) / 2 / V1, r"isochor", color=HILF,
            ha="right", va="center", fontsize=8)
    for Vx, lab in ((V1, r"$V_1$"), (V2, r"$V_2$")):
        hilfslinie(ax, [Vx, Vx], [0, Tk / Vx])
        ax.text(Vx, -0.07, lab, ha="center", va="top")
    ax.set_xlim(0, 3.2)
    ax.set_ylim(0, 2.6)
    physikachsen(ax, r"$V$", r"$p$")
    speichern(fig, "stirling")


def einschwingen():
    """Einschwingen bei Antrieb mit der Eigenfrequenz aus der Ruhe:
    exakte Lösung, Hüllkurve A(t) = A_os (1 - e^{-delta t}) und Tangente."""
    d = 0.04                                   # delta/omega_0
    w = np.sqrt(1 - d**2)
    fig, ax = plt.subplots(figsize=(12.0 * CM, 5.0 * CM))
    t = np.linspace(0, 100, 4000)              # omega_0 t
    x = np.sin(t) - (1 / w) * np.exp(-d * t) * np.sin(w * t)   # x/A_os
    A = 1 - np.exp(-d * t)
    ax.set_xlim(0, 104)
    ax.set_ylim(-1.18, 1.42)
    hilfslinie(ax, [0, 100], [1, 1])
    hilfslinie(ax, [0, 100], [-1, -1])
    ax.plot(t, x, color=ORT, lw=0.9)
    for sg in (1, -1):
        ax.plot(t, sg * A, color=KRAFT, lw=1.1, ls=(0, (4, 2.5)))
    tt = np.linspace(0, 1.15 / d, 2)
    ax.plot(tt, d * tt, color=HILF, lw=0.8)
    ax.text(101, 1, r"$A_\tx{os}$", ha="left", va="center")
    ax.text(101, -1, r"$-A_\tx{os}$", ha="left", va="center")
    ax.text(62, 1.06, r"$A(t) = A_\tx{os}\bigl(1-e^{-\delta t}\bigr)$",
            color=KRAFT, ha="left", va="bottom")
    ax.text(30.5, 1.2, r"$F_0t/(2m\omega_0)$", color=HILF,
            ha="left", va="center")
    hilfslinie(ax, [1 / d, 1 / d], [-1.0, 1 - np.exp(-1)])
    ax.text(1 / d, -1.08, r"$t = 1/\delta$", ha="center", va="top")
    physikachsen(ax, r"$\omega_0t$", r"$x$", ursprung=True)
    speichern(fig, "einschwingen")


def ericsson():
    """Idealisierter Ericsson-Prozess im pV-Diagramm: zwei Isothermen und
    zwei Isobaren, rechtsläufig (Wärmekraftmaschine)."""
    fig, ax = plt.subplots(figsize=(8.0 * CM, 5.6 * CM))
    Th, Tk, V1, V2 = 2.2, 1.1, 0.95, 1.9
    V4, V3 = V1 * Tk / Th, V2 * Tk / Th
    p1, p2 = Th / V1, Th / V2
    Va = np.linspace(V1, V2, 200)
    Vb = np.linspace(V3, V4, 200)
    ax.fill(np.concatenate([Va, [V3], Vb, [V1]]),
            np.concatenate([Th / Va, [p2], Tk / Vb, [p1]]), color=ORT,
            alpha=0.14, lw=0)
    ax.plot(Va, Th / Va, color=KRAFT, lw=1.3)
    ax.plot(Vb, Tk / Vb, color=ORT, lw=1.3)
    ax.plot([V2, V3], [p2, p2], color=BESCHL, lw=1.3)
    ax.plot([V4, V1], [p1, p1], color=BESCHL, lw=1.3)
    _kreis_pfeile(ax, Va, Th / Va, KRAFT)
    _kreis_pfeile(ax, Vb, Tk / Vb, ORT)
    n = 50
    pfeil_auf_kurve(ax, np.linspace(V2, V3, n), np.full(n, p2), 25, BESCHL)
    pfeil_auf_kurve(ax, np.linspace(V4, V1, n), np.full(n, p1), 25, BESCHL)
    pts = {"1": (V1, p1), "2": (V2, p2), "3": (V3, p2), "4": (V4, p1)}
    off = {"1": (5, 3, "left", "bottom"), "2": (5, 2, "left", "bottom"),
           "3": (-4, -4, "right", "top"), "4": (-5, 2, "right", "bottom")}
    for k, (x, y) in pts.items():
        ax.plot([x], [y], "o", color="black", ms=3)
        dx, dy, ha, va = off[k]
        ax.annotate(k, (x, y), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, va=va)
    ax.text(1.55, Th / 1.55 + 0.1, r"$T_\mathrm{h}$", color=KRAFT,
            ha="left", va="bottom")
    ax.text(0.62, Tk / 0.62 - 0.12, r"$T_\mathrm{k}$", color=ORT,
            ha="right", va="top")
    ax.text((V4 + V1) / 2, p1 + 0.1, r"isobar", color=BESCHL,
            ha="center", va="bottom", fontsize=8)
    ax.text((V2 + V3) / 2, p2 + 0.1, r"isobar", color=BESCHL,
            ha="center", va="bottom", fontsize=8)
    ax.set_xlim(0, 2.4)
    ax.set_ylim(0, 2.8)
    physikachsen(ax, r"$V$", r"$p$")
    speichern(fig, "ericsson")


def carnot():
    """Carnot-Prozess im pV-Diagramm: Isothermen bei T_h und T_k, dazwischen
    Adiabaten (kappa = 5/3), rechtsläufig."""
    fig, ax = plt.subplots(figsize=(10.0 * CM, 6.4 * CM))
    k = 5 / 3
    Th, Tk = 1.7, 1.0
    V1, V2 = 0.8, 1.7
    # Adiabaten: T V^(k-1) = const
    V4 = V1 * (Th / Tk) ** (1 / (k - 1))
    V3 = V2 * (Th / Tk) ** (1 / (k - 1))
    s = 1.0 / V3 * 3.7  # Massstab in V für die Zeichnung
    V1, V2, V3, V4 = (x * s for x in (V1, V2, V3, V4))
    c = 1.25 * V1  # p = c T / V
    def iso(T, Va, Vb):
        V = np.linspace(Va, Vb, 200)
        return V, c * T / V
    def adia(Va, Vb, T0):
        V = np.linspace(Va, Vb, 200)
        return V, c * T0 / Va * (Va / V) ** k
    a12 = iso(Th, V1, V2)
    a23 = adia(V2, V3, Th)
    a34 = iso(Tk, V3, V4)
    a41 = adia(V4, V1, Tk)
    Vr = np.concatenate([a12[0], a23[0], a34[0], a41[0]])
    pr = np.concatenate([a12[1], a23[1], a34[1], a41[1]])
    ax.fill(Vr, pr, color=ORT, alpha=0.14, lw=0)
    for (V, p), farbe in ((a12, KRAFT), (a23, HILF), (a34, ORT),
                          (a41, HILF)):
        ax.plot(V, p, color=farbe, lw=1.3)
        pfeil_auf_kurve(ax, V, p, 100, farbe)
    # Verlängerte Isothermen gestrichelt
    for T, farbe in ((Th, KRAFT), (Tk, ORT)):
        V = np.linspace(0.55 * V1, 4.0, 200)
        ax.plot(V, c * T / V, color=farbe, lw=0.6, ls=DASH_HILF, zorder=0.5)
    pts = {"1": (V1, c * Th / V1), "2": (V2, c * Th / V2),
           "3": (V3, c * Tk / V3), "4": (V4, c * Tk / V4)}
    off = {"1": (-5, 3, "right", "bottom"), "2": (5, 4, "left", "bottom"),
           "3": (5, -2, "left", "top"), "4": (-5, -4, "right", "top")}
    for kk, (x, y) in pts.items():
        ax.plot([x], [y], "o", color="black", ms=3)
        dx, dy, ha, va = off[kk]
        ax.annotate(kk, (x, y), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, va=va)
    Vm = V1 + 0.3 * (V2 - V1)
    ax.annotate(r"$Q_\mathrm{zu}$", xy=(Vm, c * Th / Vm + 0.05),
                xytext=(Vm + 0.35, c * Th / Vm + 0.75), color=KRAFT,
                ha="left", va="bottom",
                arrowprops=dict(arrowstyle="-|>", color=KRAFT, lw=0.8,
                                mutation_scale=7, shrinkA=1, shrinkB=1))
    Vm = V3 + 0.3 * (V4 - V3)
    ax.annotate(r"$Q_\mathrm{ab}$", xy=(Vm, c * Tk / Vm - 0.03),
                xytext=(Vm + 0.5, 0.07), color=ORT, ha="left", va="center",
                arrowprops=dict(arrowstyle="<|-", color=ORT, lw=0.8,
                                mutation_scale=7, shrinkA=1, shrinkB=1))
    ax.text(4.05, c * Th / 4.0, r"$T_\mathrm{h}$", color=KRAFT, ha="left",
            va="center")
    ax.text(4.05, c * Tk / 4.0, r"$T_\mathrm{k}$", color=ORT, ha="left",
            va="center")
    Vw = 0.5 * (V2 + V4)
    ax.text(Vw, 0.5 * (c * Th / V2 + c * Tk / V4), r"$W$", color=ORT,
            ha="center", va="center", fontsize=9)
    ax.set_xlim(0, 4.4)
    ax.set_ylim(0, c * Th / V1 * 1.12)
    physikachsen(ax, r"$V$", r"$p$")
    speichern(fig, "carnot")


def potential_sonne():
    """Gravitationspotential der Sonne pro Masseneinheit, Erd- und Marsbahn."""
    GM = 1.327e20
    AE = 1.496e11
    fig, ax = plt.subplots(figsize=(9.0 * CM, 5.2 * CM))
    r = np.linspace(0.9, 1.7, 300)
    u = -GM / (r * AE) / 1e6
    ax.plot(r, u, color=ORT)
    for rp, name in ((1.0, "Erde"), (1.524, "Mars")):
        up = -GM / (rp * AE) / 1e6
        ax.plot([rp], [up], "o", color="black", ms=3.5, zorder=5)
        ax.text(rp + 0.02, up - 18, rf"{name}: ${up:.0f}$\,MJ/kg".replace(
            "-", "-"), ha="left", va="top")
    ax.set_xlim(0.9, 1.7)
    ax.set_ylim(-1000, -500)
    ax.set_xlabel(r"Abstand zur Sonne $r$ in AE")
    ax.set_ylabel(r"$U_G/m$ in MJ/kg")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(length=3, width=0.6)
    speichern(fig, "potential-sonne")


def potential_erde_mond():
    """Potential pro Masseneinheit längs der Verbindungslinie Erde-Mond."""
    G = 6.674e-11
    mE, mM, d = 5.972e24, 7.342e22, 3.844e8
    RE, RM = 6.371e6, 1.737e6
    fig, ax = plt.subplots(figsize=(12.0 * CM, 5.2 * CM))

    def u(x):
        return (-G * mE / np.abs(x) - G * mM / np.abs(x - d)) / 1e6

    for a, b in ((-1.3e8, -RE), (RE, d - RM), (d + RM, 5.0e8)):
        x = np.linspace(a, b, 4000)
        ax.plot(x / 1e6, u(x), color=ORT)
    # Körper als Balken an ihrer Position
    ax.axvspan(-RE / 1e6, RE / 1e6, color=mische_hell(GESCHW, 0.4), lw=0)
    ax.axvspan((d - RM) / 1e6, (d + RM) / 1e6, color=mische_hell(HILF, 0.4),
               lw=0)
    ax.text(-7, -0.6, "Erde", ha="right", va="center")
    ax.text(d / 1e6 + 6, -7.7, "Mond", ha="left", va="bottom")
    # Sattelpunkt L1
    xs = np.linspace(2.8e8, 3.7e8, 20001)
    i = np.argmax(u(xs))
    ax.plot([xs[i] / 1e6], [u(xs[i])], "o", color="black", ms=3, zorder=5)
    ax.text(xs[i] / 1e6 - 8, u(xs[i]) + 0.25, r"$F_G = 0$", ha="right",
            va="bottom")
    ax.set_xlim(-130, 500)
    ax.set_ylim(-8, 0)
    ax.set_xlabel(r"Ort $x$ auf der Verbindungslinie in $10^3$\,km")
    ax.set_ylabel(r"$U_G/m$ in MJ/kg")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(length=3, width=0.6)
    speichern(fig, "potential-erde-mond")


def terme_erzwungen():
    """Beiträge der Terme der Bewegungsgleichung im stationären Zustand."""
    w0, d = 1.0, 0.2                    # omega_0 = 1, delta/omega_0 = 0.2
    fig, axs = plt.subplots(1, 3, figsize=(14.5 * CM, 4.4 * CM), sharey=True)
    fig.subplots_adjust(wspace=0.12)
    for ax, eta in zip(axs, (0.2, 1.0, 3.0)):
        W = eta * w0
        A = 1 / np.sqrt((w0**2 - W**2)**2 + 4 * d**2 * W**2)   # m = F0 = 1
        ph = np.arctan2(2 * d * W, w0**2 - W**2)
        t = np.linspace(0, 2 * np.pi / W, 300)
        x = A * np.cos(W * t - ph)
        v = -A * W * np.sin(W * t - ph)
        a = -A * W**2 * np.cos(W * t - ph)
        tau = t * W / (2 * np.pi)
        ax.plot(tau, np.cos(W * t), color="black", lw=1.0, ls=(0, (4, 2)),
                label=r"$F_\tx{ext}$")
        ax.plot(tau, w0**2 * x, color=ORT, label=r"$Dx$")
        ax.plot(tau, 2 * d * v, color=GESCHW, label=r"$b\dot x$")
        ax.plot(tau, a, color=BESCHL, label=r"$m\ddot x$")
        ax.axhline(0, color=HILF, lw=0.5, zorder=0)
        ax.set_xlim(0, 1)
        ax.set_ylim(-3.2, 3.2)
        ax.set_xticks([0, 0.5, 1])
        ax.set_xticklabels(["$0$", r"$\tfrac12$", "$1$"])
        ax.set_xlabel(r"$t/T_\Omega$")
        ax.set_title(rf"$\Omega/\omega_0 = {eta:g}$", fontsize=10)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(length=3, width=0.6)
    axs[0].set_ylabel(r"Kraft$/F_0$")
    axs[0].set_yticks([-3, 0, 3])
    axs[2].legend(loc="upper right", fontsize=8, frameon=False,
                  bbox_to_anchor=(1.32, 1.05), handlelength=1.8)
    speichern(fig, "terme-erzwungen")


def multiplizitaet():
    """Binomialverteilung der Teilchen auf zwei Hälften, N = 20 und N = 10000."""
    from math import lgamma
    fig, axs = plt.subplots(1, 2, figsize=(14.0 * CM, 4.4 * CM), sharey=True)
    fig.subplots_adjust(wspace=0.12)
    for ax, N in zip(axs, (20, 10000)):
        n = np.arange(N + 1)
        lg = np.array([lgamma(N + 1) - lgamma(k + 1) - lgamma(N - k + 1)
                       for k in n])
        w = np.exp(lg - lg.max())
        if N <= 100:
            ax.bar(n / N, w, width=0.8 / N, color=mische_hell(ORT, 0.25),
                   edgecolor=ORT, lw=0.5)
        else:
            ax.fill_between(n / N, w, color=mische_hell(ORT, 0.25), lw=0)
            ax.plot(n / N, w, color=ORT, lw=1.0)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1.1)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
        ax.set_xticklabels(["$0$", "$0{,}25$", "$0{,}5$", "$0{,}75$", "$1$"])
        ax.set_xlabel(r"Anteil links $n/N$")
        ax.text(0.04, 1.0, rf"$N = {N}$" if N < 1000 else r"$N = 10\,000$",
                ha="left", va="top")
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(length=3, width=0.6)
    axs[0].set_ylabel(r"$\Omega(n)/\Omega_\tx{max}$")
    axs[0].set_yticks([0, 0.5, 1])
    axs[0].set_yticklabels(["$0$", "$0{,}5$", "$1$"])
    speichern(fig, "multiplizitaet")


def phasendiagramm():
    """Schematisches pT-Phasendiagramm eines reinen Stoffs."""
    fig, ax = plt.subplots(figsize=(10.0 * CM, 6.4 * CM))
    Ttr, ptr = 1.0, 0.55
    Tkr, pkr = 2.6, 2.7
    # Sublimationskurve (exponentiell bis zum Tripelpunkt)
    T = np.linspace(0.35, Ttr, 100)
    ps = ptr * np.exp(4.5 * (T - Ttr))
    # Dampfdruckkurve vom Tripelpunkt zum kritischen Punkt
    T2 = np.linspace(Ttr, Tkr, 200)
    k = np.log(pkr / ptr) / (Tkr - Ttr)
    pd = ptr * np.exp(k * (T2 - Ttr))
    # Schmelzkurve: steil nach oben
    p3 = np.linspace(ptr, 3.3, 50)
    T3 = Ttr + 0.06 * (p3 - ptr)
    for x, y in ((T, ps), (T2, pd), (T3, p3)):
        ax.plot(x, y, color=ORT, lw=1.3)
    ax.plot([Ttr], [ptr], "o", color="black", ms=3.5, zorder=5)
    ax.plot([Tkr], [pkr], "o", color="black", ms=3.5, zorder=5)
    ax.annotate("Tripelpunkt", xy=(Ttr, ptr), xytext=(Ttr + 0.75, 0.2),
                ha="left", va="center", fontsize=8,
                arrowprops=dict(arrowstyle="-", color=HILF, lw=0.6,
                                shrinkA=1, shrinkB=2))
    ax.text(Tkr + 0.07, pkr - 0.05, "kritischer\nPunkt", ha="left",
            va="top", fontsize=8, linespacing=1.0)
    ax.text(0.55, 2.2, "fest", ha="center", va="center")
    ax.text(1.75, 2.75, "flüssig", ha="center", va="center")
    ax.text(2.55, 0.9, "gasförmig", ha="center", va="center")
    # Isobare bei p0
    p0 = 1.6
    Tsch = Ttr + 0.06 * (p0 - ptr)
    Tsied = Ttr + np.log(p0 / ptr) / k
    ax.annotate("", xy=(3.05, p0), xytext=(0.25, p0),
                arrowprops=dict(arrowstyle="-|>", color=GESCHW, lw=1.0,
                                shrinkA=0, shrinkB=0, mutation_scale=7))
    ax.text(0.12, p0, r"$p_0$", ha="right", va="center")
    for Tx, lab in ((Tsch, r"$T_\mathrm{s}$"), (Tsied, r"$T_\mathrm{v}$")):
        ax.plot([Tx], [p0], "o", color=GESCHW, ms=3, zorder=5)
        hilfslinie(ax, [Tx, Tx], [0, p0])
        ax.text(Tx, -0.08, lab, ha="center", va="top")
    # Druck senken bei fester Temperatur
    Tr = 1.45
    pr = ptr * np.exp(k * (Tr - Ttr))
    ax.annotate("", xy=(Tr, 0.55), xytext=(Tr, 2.35),
                arrowprops=dict(arrowstyle="-|>", color=KRAFT, lw=1.0,
                                shrinkA=0, shrinkB=0, mutation_scale=7))
    ax.plot([Tr], [pr], "o", color=KRAFT, ms=3, zorder=5)
    ax.text(Tr + 0.06, 2.2, "Druck\nsenken", color=KRAFT, ha="left",
            va="center", fontsize=8, linespacing=1.0)
    ax.set_xlim(0, 3.4)
    ax.set_ylim(0, 3.4)
    physikachsen(ax, r"$T$", r"$p$")
    speichern(fig, "phasendiagramm")


def van_der_waals():
    """Van-der-Waals-Isothermen in reduzierten Grössen mit
    Maxwell-Konstruktion und Koexistenzgebiet."""
    def bisektion(f, a, b, n=80):
        fa = f(a)
        for _ in range(n):
            c = 0.5 * (a + b)
            fc = f(c)
            if (fc > 0) == (fa > 0):
                a, fa = c, fc
            else:
                b = c
        return 0.5 * (a + b)

    def p(v, t):
        return 8 * t / (3 * v - 1) - 3 / v**2

    def maxwell(t):
        # Extremwerte der Schleife
        vs = np.linspace(0.36, 8, 40000)
        dp = np.gradient(p(vs, t), vs)
        i_min = np.where((dp[:-1] < 0) & (dp[1:] > 0))[0][0]
        i_max = np.where((dp[:-1] > 0) & (dp[1:] < 0))[0][0]
        pmin, pmax = max(p(vs[i_min], t), 1e-3), p(vs[i_max], t)

        def wurzeln(ps):
            r = np.roots([3 * ps, -(ps + 8 * t), 9, -3])
            r = np.sort(r[np.abs(r.imag) < 1e-9].real)
            return r[0], r[-1], r[1]

        def flaeche(ps):
            vl, vg, _ = wurzeln(ps)
            vv = np.linspace(vl, vg, 4001)
            return np.trapezoid(p(vv, t) - ps, vv)

        ps = bisektion(flaeche, pmin + 1e-6, pmax - 1e-6)
        vl, vg, vm = wurzeln(ps)
        return ps, vl, vg, vm

    fig, ax = plt.subplots(figsize=(10.5 * CM, 6.6 * CM))
    vmax = 4.6
    # Koexistenzgebiet (Binodale)
    ts = np.linspace(0.85, 0.9999, 60)
    bl, bg, bp = [], [], []
    for t in ts:
        ps, vl, vg, _ = maxwell(t)
        bl.append(vl)
        bg.append(vg)
        bp.append(ps)
    xb = np.concatenate([bl, [1.0], bg[::-1]])
    yb = np.concatenate([bp, [1.0], bp[::-1]])
    m = xb < vmax
    ax.plot(xb[m], yb[m], color=HILF, lw=LW_HILF, ls=DASH_HILF, zorder=1)
    farben = {1.25: KRAFT, 1.0: DREH, 0.85: ORT}
    for t, farbe in farben.items():
        v = np.linspace(0.45, vmax, 600)
        pv = p(v, t)
        m = pv < 2.6
        if t < 1:
            ps, vl, vg, vm = maxwell(t)
            ax.plot(v[m], pv[m], color=farbe, lw=0.8, ls=(0, (2, 1.5)),
                    alpha=0.8)
            # reale Isotherme
            vr = v[m]
            pr = np.where((vr > vl) & (vr < vg), ps, p(vr, t))
            ax.plot(vr, pr, color=farbe, lw=1.4)
            vv = np.linspace(vl, vg, 400)
            ax.fill_between(vv, p(vv, t), ps, where=p(vv, t) < ps,
                            facecolor="none", edgecolor=KRAFT, hatch="////",
                            lw=0, interpolate=True)
            ax.fill_between(vv, p(vv, t), ps, where=p(vv, t) > ps,
                            facecolor="none", edgecolor=KRAFT, hatch="////",
                            lw=0, interpolate=True)
        else:
            ax.plot(v[m], pv[m], color=farbe, lw=1.4)
    ax.plot([1.0], [1.0], "o", color="black", ms=3.5, zorder=5)
    ax.text(1.08, 1.06, "K", ha="left", va="bottom")
    for t, lab, dy in ((1.25, r"$T > T_\mathrm{krit}$", 0.06),
                       (1.0, r"$T = T_\mathrm{krit}$", 0.0),
                       (0.85, r"$T < T_\mathrm{krit}$", -0.08)):
        ax.text(vmax + 0.08, p(vmax, t) + dy, lab, color=farben[t],
                ha="left", va="center", fontsize=8)
    ax.annotate("flüssig", xy=(0.56, 1.45), xytext=(0.05, 1.75),
                ha="center", va="bottom", fontsize=8,
                arrowprops=dict(arrowstyle="-", color=HILF, lw=0.6,
                                shrinkA=1, shrinkB=1))
    ax.text(1.75, 0.3, "Flüssigkeit\n+ Dampf", ha="center", va="center",
            fontsize=8, linespacing=1.0, color=HILF)
    ax.text(3.6, 1.35, "Gas", ha="center", va="center", fontsize=8)
    ax.set_xlim(-0.45, vmax + 0.1)
    ax.set_ylim(0, 2.6)
    physikachsen(ax, r"$V$", r"$p$")
    speichern(fig, "van-der-waals")


def mische_hell(c, f=0.45):
    return tuple(1 - (1 - x) * (1 - f) for x in c)


ALLE = {
    "bewegungsdiagramme": bewegungsdiagramme,
    "senkrechter-wurf": senkrechter_wurf,
    "waagrechter-wurf": waagrechter_wurf,
    "kleinwinkel": kleinwinkel,
    "fluidreibung": fluidreibung,
    "potential-erde": potential_erde,
    "potential-sonne": potential_sonne,
    "terme-erzwungen": terme_erzwungen,
    "multiplizitaet": multiplizitaet,
    "phasendiagramm": phasendiagramm,
    "van-der-waals": van_der_waals,
    "potential-erde-mond": potential_erde_mond,
    "potentialkurve": potentialkurve,
    "veff": veff,
    "kegelschnitte": kegelschnitte,
    "harm-naeherung": harm_naeherung,
    "ho-loesung": ho_loesung,
    "ho-energie": ho_energie,
    "schwingfall": schwingfall,
    "daempfung": daempfung,
    "energie-gedaempft": energie_gedaempft,
    "gradient": gradient,
    "barometrisch": barometrisch,
    "schwebung": schwebung,
    "resonanz": resonanz,
    "leistung-resonanz": leistung_resonanz,
    "dgl-erste-ordnung": dgl_erste_ordnung,
    "pendel-angetrieben": pendel_angetrieben,
    "komplexe-ebene": komplexe_ebene,
    "ueberlagerung": ueberlagerung,
    "schwebung-frequenzen": schwebung_frequenzen,
    "gasthermometer": gasthermometer,
    "waermekapazitaet-n2": waermekapazitaet_n2,
    "zustandsaenderungen": zustandsaenderungen,
    "kreisprozess": kreisprozess,
    "zustandsflaeche": zustandsflaeche,
    "stirling": stirling,
    "carnot": carnot,
    "einschwingen": einschwingen,
    "ericsson": ericsson,
}

if __name__ == "__main__":
    namen = sys.argv[1:] or list(ALLE)
    print(f"Schreibe nach {AUSGABE}:")
    for n in namen:
        ALLE[n]()
