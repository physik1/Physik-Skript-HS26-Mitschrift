"""Abbildungen Kapitel 6 (Schwingungen)."""
import numpy as np

from abb import Graph, Skizze, abbildung, geo
from abb.koerper import kugel
from abb.stil import (GESCHW, HILF, KONTUR, KOERPER, KOERPER_DUNKEL,  # noqa
                      KRAFT, LW_ACHSE, LW_KURVE, ORT, TEXT, mische)
from kap3 import KRAFT_HELL
from kap5 import kreuz

P = geo.P


@abbildung("kreis-projektion")
def kreis_projektion():
    s = Skizze("kreis-projektion")
    R, ph = 1.4, 50
    O = P(0, 0)
    for a, b, lab in ((P(-1.9, 0), P(1.9, 0), r"$x$"),
                      (P(0, -1.9), P(0, 1.9), r"$y$")):
        s.pfeil(a, b, farbe=TEXT, lw=LW_ACHSE, klein=True, label=lab, z=4)
    s.linie(geo.kreis(O, R), farbe=mische(TEXT, (1, 1, 1), 0.3), lw=0.9, z=2)
    M = R * geo.richtung(ph)
    s.pfeil(O, M, farbe=ORT_HELL, label=r"$r$", wo="mitte", z=5)
    s.winkelbogen(O, 0, ph, r=0.45, label=r"$\varphi$")
    s.pfeil(M, M + 0.75 * geo.richtung(ph + 90), farbe=GESCHW,
            label=r"$\vec v$", wo="mitte-r", abstand=0.16, z=6)
    kugel(s, M, 0.09, farbe=mische(TEXT, (1, 1, 1), 0.35), z=7)
    s.hilfslinie([M, P(M[0], 0)])
    s.linie([O, P(M[0], 0)], farbe=ORT, lw=2.0, z=4)
    s.text(P(M[0] / 2, -0.1), r"$x(t)$", anker="s", farbe=ORT)
    s.linie([O, P(0, M[1])], farbe=ORT, lw=2.0, z=4)
    s.text(P(-0.1, M[1] / 2), r"$y(t)$", anker="w", farbe=ORT)
    o = P(3.0, 0)
    g = Graph(s, 0, 1.0, 1.0, ursprung=o)
    g.achsen(0, 7.0, -1.9, 1.9, r"$t$", r"$y$")
    w = 1.2
    t = np.linspace(0, 6.5, 300)
    g.kurve(t, R * np.sin(w * t + np.radians(ph)), farbe=ORT, lw=LW_KURVE,
            z=4)
    for y, lab in ((R, r"$A_0$"), (-R, r"$-A_0$")):
        s.hilfslinie([g(0, y), g(6.6, y)])
        s.text(g(0, y) + P(-0.1, 0), lab, anker="w")
    tA = np.radians(90 - ph) / w
    tB = tA + 2 * np.pi / w
    for tt in (tA, tB):
        s.hilfslinie([g(tt, R), g(tt, 1.8)])
    s.mass(g(tA, 1.68), g(tB, 1.68), r"$T = 2\pi/\omega_0$", anker="n")
    s.hilfslinie([M, g(0, M[1])])
    s.punkt(g(0, M[1]), farbe=ORT, r=0.05)
    return s


ORT_HELL = mische(ORT, (1, 1, 1), 0.35)


@abbildung("pendel")
def pendel():
    s = Skizze("pendel")
    ph = 22
    # (a) physikalisches Pendel, um den Lagerpunkt D gedreht
    form = np.vstack([[P(0, 0.35), P(0.3, 0.2), P(0.35, -2.4)],
                      geo.bezier(P(0.35, -2.4), P(0.35, -3.1), P(-0.35, -3.1),
                                 P(-0.35, -2.4), 30),
                      [P(-0.3, 0.2)]])
    form = np.array([geo.drehe(p, ph) for p in form])
    s.verlauf(form, c1=mische(KOERPER, (1, 1, 1), 0.45), c2=KOERPER_DUNKEL,
              richtung=(1, -0.3), z=2)
    d = 2.0
    S = geo.drehe(P(0, -d), ph)
    s.hilfslinie([P(0, 0), P(0, -2.9)])
    e = geo.drehe(P(-1, 0), ph)
    s.mass(P(0, 0) + 0.6 * e, S + 0.6 * e, None)
    s.linie([P(0, 0) + 0.08 * e, 0.72 * e], farbe=HILF, lw=0.5, z=3)
    s.linie([S + 0.12 * e, S + 0.72 * e], farbe=HILF, lw=0.5, z=3)
    s.text((S + 0.6 * e) / 2 + 0.6 * e / 2 + 0.12 * e, r"$d$", anker="w")
    kreuz(s, S)
    s.pfeil(S, S + P(0, -1.0), farbe=KRAFT, label=r"$\vec F_G$", z=7)
    s.flaeche(geo.kreis(P(0, 0), 0.07, n=30), farbe=(1, 1, 1), kontur=TEXT,
              lw=0.9, z=8)
    s.text(P(0, -4.75), r"(a) physikalisches Pendel", anker="s")
    # (b) mathematisches Pendel
    o = P(5.2, 0)
    s.boden(o + P(-0.8, 0), o + P(0.8, 0), seite=1)
    s.hilfslinie([o, o + P(0, -2.3)])
    l = 2.8
    M = o + l * geo.richtung(-90 + ph)
    s.linie([o, M], farbe=KONTUR, lw=0.9, z=3)
    s.text((o + M) / 2 + P(0.1, 0), r"$l$", anker="e")
    s.winkelbogen(o, -90, -90 + ph, r=0.9, label=r"$\varphi$")
    FG = 1.3
    s.pfeil(M, M + P(0, -FG), farbe=KRAFT, label=r"$\vec F_G$", z=7)
    s.pfeil(M, M + FG * np.sin(np.radians(ph)) * geo.richtung(180 + ph),
            farbe=KRAFT_HELL, label=r"$-mg\sin\varphi$", z=7)
    kugel(s, M, 0.16, farbe=mische(TEXT, (1, 1, 1), 0.35), z=8)
    s.text(o + P(0, -4.75), r"(b) mathematisches Pendel", anker="s")
    return s


@abbildung("normalmoden")
def normalmoden():
    """Normalmoden zweier gleicher, durch eine Feder gekoppelter Pendel."""
    s = Skizze("normalmoden")
    d, l, ph = 2.4, 3.0, 11
    for ox, (s1, s2), titel in (
            (0.0, (1, 1), r"(a) gleichläufig, $z_1 \equiv 0$"),
            (5.4, (1, -1), r"(b) gegenläufig, $z_2 \equiv 0$")):
        s.boden(P(ox - 0.7, 0), P(ox + d + 0.7, 0), seite=1)
        enden = []
        for x0, sg, lab in ((ox, s1, r"$x_1$"), (ox + d, s2, r"$x_2$")):
            A = P(x0, 0)
            B = A + l * geo.richtung(-90 + sg * ph)
            R = A + P(0, -l * np.cos(np.radians(ph)))
            yf = -l * np.cos(np.radians(ph))
            xs = sorted([ox + l * np.sin(np.radians(s1 * ph)),
                         ox + d + l * np.sin(np.radians(s2 * ph))])
            if xs[0] < x0 < xs[1]:
                s.hilfslinie([A, P(x0, yf + 0.3)])
                s.hilfslinie([P(x0, yf - 0.3), A + P(0, -l - 0.25)])
            else:
                s.hilfslinie([A, A + P(0, -l - 0.25)])
            s.linie([A, B], farbe=KONTUR, lw=0.9, z=3)
            s.punkt(A, z=8)
            y = R[1] - 0.5
            s.hilfslinie([B, P(B[0], y - 0.08)])
            s.pfeil(P(R[0], y), P(B[0], y), farbe=ORT, lw=1.0, klein=True,
                    z=6)
            s.text(P((R[0] + B[0]) / 2, y - 0.12), lab, anker="s",
                   farbe=ORT)
            enden.append(B)
        s.feder(enden[0], enden[1], windungen=7, breite=0.22)
        for B in enden:
            kugel(s, B, 0.17, farbe=mische(TEXT, (1, 1, 1), 0.35), z=6)
        s.text((enden[0] + enden[1]) / 2 + P(0, 0.3), r"$D$", anker="n")
        s.text(P(ox + d / 2, -l - 1.25), titel, anker="s")
    return s
