"""Abbildungen Kapitel 5 (Starre Körper)."""
import numpy as np

from abb.skizze import anker_fuer
from abb import Skizze, abbildung, geo
from abb.figur import silhouette
from abb.koerper import klotz, kugel
from abb.stil import (BESCHL, DREH, GESCHW, HILF, KONTUR, KOERPER,  # noqa
                      METALL, METALL_DUNKEL as METALL_D, METALL_HELL as METALL_H,
                      KOERPER_DUNKEL, KOERPER_HELL, KRAFT, LW_ACHSE, LW_BAHN, LW_MASS,
                      ORT, TEXT, WASSER, mische)
from kap3 import HAUT, KRAFT_HELL, becken

P = geo.P
BAHN = mische(TEXT, (1, 1, 1), 0.2)
ORT_HELL = mische(ORT, (1, 1, 1), 0.4)
DREH_HELL = mische(DREH, (1, 1, 1), 0.4)


def kreuz(s, p, d=0.09, farbe=KRAFT, lw=1.2):
    for a, b in ((P(-d, -d), P(d, d)), (P(-d, d), P(d, -d))):
        s.linie([p + a, p + b], farbe=farbe, lw=lw, z=9)


def sp_kreis(s, p, r=0.07):
    s.flaeche(geo.kreis(p, r, n=30), farbe=(1, 1, 1), kontur=KRAFT, lw=0.9,
              z=9)


def blob(s, pts, z=1):
    """Glatter, unregelmässiger Körper durch Stützpunkte (periodischer
    Catmull-Rom-Spline)."""
    pts = [np.asarray(p, float) for p in pts]
    n = len(pts)
    kurve = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        for t in np.linspace(0, 1, 20, endpoint=False):
            t2, t3 = t * t, t * t * t
            kurve.append(0.5 * (2 * p1 + (-p0 + p2) * t +
                                (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 +
                                (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    kurve = np.array(kurve)
    s.verlauf(kurve, c1=mische(KOERPER, (1, 1, 1), 0.5), c2=KOERPER,
              richtung=(0.4, -1), z=z)
    return kurve


def quader(s, o, a, b, c, k=0.4, psi=37, z=2, farbe=KOERPER):
    """Quader im Schrägbild: Breite a, Höhe c, Tiefe b (verkürzt)."""
    o = np.asarray(o, float)
    t = k * b * geo.richtung(psi)
    A, B, C, D = o, o + P(a, 0), o + P(a, c), o + P(0, c)
    s.verlauf([A, B, C, D], c1=mische(farbe, (1, 1, 1), 0.35),
              c2=mische(farbe, (1, 1, 1), 0.1), richtung=(0.3, -1), z=z)
    s.verlauf([D, C, C + t, D + t], c1=mische(farbe, (1, 1, 1), 0.65),
              c2=mische(farbe, (1, 1, 1), 0.45), richtung=(1, 0), z=z)
    s.verlauf([B, B + t, C + t, C], c1=mische(farbe, (0, 0, 0), 0.05),
              c2=mische(farbe, (0, 0, 0), 0.2), richtung=(1, 0), z=z)
    return o + P(a / 2, c / 2) + t / 2, t


def zylinder_flach(s, mu, R, h, ry=0.15, z=2, farbe=KOERPER):
    """Stehender Zylinder (Seitenansicht leicht von oben)."""
    mu = np.asarray(mu, float)
    unten = geo.ellipse(mu, R, ry, 180, 360, 40)
    oben = geo.ellipse(mu + P(0, h), R, ry, 0, 180, 40)
    mantel = np.vstack([unten, oben])
    s.verlauf(mantel, c1=mische(farbe, (1, 1, 1), 0.45),
              c2=mische(farbe, (0, 0, 0), 0.15), richtung=(1, 0), z=z)
    s.flaeche(geo.ellipse(mu + P(0, h), R, ry, n=60),
              farbe=mische(farbe, (1, 1, 1), 0.55), kontur=KONTUR, z=z + 0.5)


@abbildung("voxel")
def voxel():
    s = Skizze("voxel")
    blob(s, [P(1.4, 0.9), P(2.1, 2.3), P(3.6, 2.7), P(4.7, 2.0), P(4.6, 0.8),
             P(3.4, 0.4), P(2.2, 0.4)])
    V = P(3.3, 1.55)
    quader(s, V, 0.32, 0.32, 0.32, k=0.5, psi=40, z=4, farbe=ORT_HELL)
    O = P(0, 0)
    s.pfeil(O, V, farbe=ORT, z=6)
    s.text(O + 0.32 * V + P(0.05, -0.1), r"$\vec r$", anker="se", farbe=ORT)
    s.punkt(O)
    s.text(O + P(-0.08, -0.08), r"$O$", anker="sw")
    s.text(P(3.88, 1.8), r"$\dd V$", anker="e")
    s.text(P(5.1, 2.75), r"$\dd m = \rho(\vec r)\,\dd V$", anker="e")
    s.text(P(5.1, 2.25), r"$M = \int\dd m$", anker="e")
    return s


@abbildung("symmetrie")
def symmetrie():
    s = Skizze("symmetrie")
    kugel(s, P(0, 0), 0.75, z=2)
    s.linie(geo.ellipse(P(0, 0), 0.75, 0.22, 180, 360, 40), farbe=HILF,
            lw=0.5, strich=(0, (3, 2)), z=3)
    kreuz(s, P(0, 0))
    s.text(P(0, -0.95), r"Kugel", anker="s")
    M, t = quader(s, P(2.0, -0.6), 1.1, 1.1, 1.1, k=0.45, psi=37)
    o = P(2.0, -0.6)
    s.hilfslinie([o, o + P(1.1, 1.1) + t])
    s.hilfslinie([o + P(1.1, 0), o + P(0, 1.1) + t])
    kreuz(s, M)
    s.text(P(2.55, -0.75), r"Würfel", anker="s")
    M, t = quader(s, P(4.4, -0.25), 1.6, 1.2, 0.18, k=0.45, psi=37)
    kreuz(s, M)
    s.text(P(5.2, -0.75), r"Platte", anker="s")
    zylinder_flach(s, P(7.9, -0.6), 0.5, 1.4)
    s.hilfslinie([P(7.9, -0.85), P(7.9, 1.05)])
    kreuz(s, P(7.9, 0.1))
    s.text(P(7.9, -0.9), r"Zylinder", anker="s")
    return s


@abbildung("hebelarm")
def hebelarm():
    s = Skizze("hebelarm")
    O, Pp = P(0, 0), P(3.2, 1.4)
    d = geo.einheit(P(0.5, 1.0))
    s.hilfslinie([Pp - 3.0 * d, Pp + 2.2 * d])
    s.text(Pp + 2.25 * d, r"Wirkungslinie", anker="n", farbe=HILF)
    s.pfeil(Pp, Pp + 1.6 * d, farbe=KRAFT, label=r"$\vec F$", wo="mitte",
            z=7)
    s.pfeil(O, Pp, farbe=ORT, label=r"$\vec r$", wo="mitte-r", z=6)
    Q = geo.lotfuss(O, Pp, Pp + d)
    s.linie([O, Q], farbe=DREH, lw=1.2, z=5)
    nq = -geo.einheit(geo.normal(Q - O))   # unterhalb der Strecke
    s.text((O + Q) / 2 + 0.1 * nq, r"$r_\perp$", anker=anker_fuer(nq),
           farbe=DREH)
    s.rechter_winkel(Q, O - Q, d, s=0.2)
    s.punkt(O)
    s.punkt(Pp)
    s.text(O + P(-0.08, -0.08), r"$O$", anker="sw")
    s.text(Pp + P(0.12, -0.05), r"$P$", anker="e")
    s.text(P(3.0, -0.4), r"$\abs{\vec M} = r_\perp F$", anker="e",
           farbe=DREH)
    return s


@abbildung("wirkungslinien")
def wirkungslinien():
    s = Skizze("wirkungslinien")
    blob(s, [P(-1.9, 0.1), P(-1.2, 0.95), P(0.2, 0.85), P(1.6, 0.55),
             P(1.9, -0.4), P(0.8, -1.0), P(-0.8, -0.85), P(-1.7, -0.6)])
    P1, P2 = P(-1.2, 0.2), P(1.0, -0.4)
    F1, F2 = P(0.72, 0.81), P(-0.35, 1.0)
    Q = geo.schnitt(P1, P1 + F1, P2, P2 + F2)
    e1, e2 = geo.einheit(F1), geo.einheit(F2)
    s.hilfslinie([P1 - 0.5 * e1, Q + 0.6 * e1])
    s.hilfslinie([P2 - 0.4 * e2, Q + 0.5 * e2])
    s.pfeil(P1, P1 + F1, farbe=KRAFT, label=r"$\vec F_1$", wo="mitte-r", z=7)
    s.pfeil(P2, P2 + F2, farbe=KRAFT, label=r"$\vec F_2$", wo="mitte-r",
            z=7)
    s.punkt(P1, z=8)
    s.punkt(P2, z=8)
    s.text(P1 + P(0.08, -0.08), r"$P_1$", anker="se")
    s.text(P2 + P(-0.1, 0), r"$P_2$", anker="w")
    T = Q + F1
    s.pfeil(Q, T, farbe=KRAFT_HELL, label=r"$\vec F_1$", wo="mitte-r", z=6)
    s.pfeil(T, T + F2, farbe=KRAFT_HELL, label=r"$\vec F_2$", wo="mitte-r",
            z=6)
    s.pfeil(Q, Q + F1 + F2, farbe=KRAFT, lw=1.6,
            label=r"$\vec F = \vec F_1+\vec F_2$", z=7)
    s.punkt(Q, z=8)
    s.text(Q + P(-0.12, 0), r"$Q$", anker="w")
    s.text(P(-1.1, 1.45), r"Wirkungslinien", anker="w", farbe=HILF)
    return s


@abbildung("parallele-kraefte")
def parallele_kraefte():
    s = Skizze("parallele-kraefte")
    P1, P2 = P(0, 0), P(4, 0)
    kontur = np.vstack([geo.kreis(P(4.2, 0), 0.5, -90, 90, 20),
                        geo.kreis(P(-0.2, 0), 0.5, 90, 270, 20)])
    s.verlauf(kontur, c1=mische(KOERPER, (1, 1, 1), 0.5), c2=KOERPER,
              richtung=(0.2, -1), z=1)
    F1, F2 = P(0, -1.6), P(0, -1.0)
    F3 = P(-1.0, 0)
    s1, s2 = F1 + F3, F2 - F3
    Q = geo.schnitt(P1, P1 + s1, P2, P2 + s2)
    s.hilfslinie([P1 + s1, Q, P2 + s2])
    s.pfeil(P1, P1 + F3, farbe=DREH, label=r"$\vec F_3$", z=7)
    s.pfeil(P2, P2 - F3, farbe=DREH, label=r"$\vec F_4 = -\vec F_3$",
            z=7)
    s.pfeil(P1, P1 + F1, farbe=KRAFT, label=r"$\vec F_1$", z=7)
    s.pfeil(P2, P2 + F2, farbe=KRAFT, label=r"$\vec F_2$", z=7)
    s.pfeil(P1, P1 + s1, farbe=KRAFT_HELL, label=r"$\vec F_1^{\,*}$", z=6)
    s.pfeil(P2, P2 + s2, farbe=KRAFT_HELL, label=r"$\vec F_2^{\,*}$", z=6)
    s.hilfslinie([Q, P(Q[0], -2.4)])
    s.pfeil(Q, Q + F1 + F2, farbe=KRAFT, lw=1.6, label=r"$\vec F$",
            wo="mitte", z=7)
    s.punkt(Q, z=8)
    s.text(Q + P(0, 0.12), r"$Q$", anker="n")
    for p, lab, a in ((P1, r"$P_1$", "se"), (P2, r"$P_2$", "sw")):
        s.punkt(p, z=8)
        s.text(p + P(0.08 if a == "se" else -0.08, -0.08), lab, anker=a)
    return s


@abbildung("kraeftepaar")
def kraeftepaar():
    s = Skizze("kraeftepaar")
    s.verlauf([P(-2.6, -0.5), P(2.6, -0.5), P(2.6, 0.5), P(-2.6, 0.5)],
              c1=mische(KOERPER, (1, 1, 1), 0.5), c2=KOERPER,
              richtung=(0.2, -1), z=1)
    P1, P2 = P(-2.0, 0), P(2.0, 0)
    s.hilfslinie([P1 + P(0, -1.4), P1 + P(0, 0.85)])
    s.hilfslinie([P2 + P(0, -1.4), P2 + P(0, 1.2)])
    s.pfeil(P1, P1 + P(0, -1.2), farbe=KRAFT, label=r"$\vec F_1$", z=7)
    s.pfeil(P2, P2 + P(0, 1.2), farbe=KRAFT,
            label=r"$\vec F_2 = -\vec F_1$", z=7)
    s.pfeil(P1, P2, farbe=ORT_HELL, label=r"$\vec r_{12}$", wo="mitte-r",
            z=6)
    s.punkt(P1, z=8)
    s.punkt(P2, z=8)
    s.drehpfeil(P(0, 0.25), 0.64, 20, 160, farbe=DREH, z=7)
    s.text(P(-0.5, 1.0), r"$\vec M = -\vec r_{12}\times\vec F_1$", anker="n",
           farbe=DREH)
    return s


@abbildung("leiter")
def leiter():
    s = Skizze("leiter")
    al, l = 62, 5.2
    W = l * geo.richtung(al)
    xw = W[0]
    s.boden(P(-0.4, 0), P(xw, 0))
    s.boden(P(xw, 0), P(xw, W[1] + 0.4), seite=1)
    F = P(0, 0)
    e = geo.einheit(W)
    n = geo.normal(e) * 0.11
    for sg in (1, -1):
        s.linie([F + sg * n, W + sg * n], farbe=mische(KONTUR, (1, 1, 1), .2),
                lw=1.6, z=3)
    for t in np.arange(0.08, 1.0, 0.09):
        s.linie([F + t * W - n, F + t * W + n], farbe=mische(KONTUR,
                                                             (1, 1, 1), .35),
                lw=0.9, z=3)
    S = 0.5 * W
    tP = 0.76
    Pp = tP * W
    s.winkelbogen(F, 0, al, r=1.45, label=r"$\alpha$")
    G = 0.85
    FW = G * (0.5 + tP) / np.tan(np.radians(al))
    s.pfeil(S, S + P(0, -G), farbe=KRAFT, label=r"$\vec F_{G,\tx{L}}$",
            wo="mitte", z=7)
    # Beschriftung links der Leiter: rechts wäre zwischen Pfeil und Wand
    # kein Platz (sie würde die Wand schneiden)
    bp = s.pfeil(Pp, Pp + P(0, -G), farbe=KRAFT, z=7)
    s.text(Pp + P(-0.62, -0.55), r"$\vec F_{G,\tx{P}}$", anker="w",
           farbe=KRAFT, besitzer=bp)
    kugel(s, Pp, 0.1, farbe=mische(TEXT, (1, 1, 1), 0.35), z=8)
    s.pfeil(F, F + P(0, 2 * G), farbe=KRAFT, label=r"$\vec F_N$",
            wo="mitte", z=7)
    bh = s.pfeil(F, F + P(FW, 0), farbe=KRAFT, z=7)
    s.text(F + P(FW + 0.15, 0.06), r"$\vec F_\tx{H}$", anker="ne",
           farbe=KRAFT, besitzer=bh)
    s.pfeil(W, W + P(-FW, 0), farbe=KRAFT, label=r"$\vec F_\tx{W}$", z=7)
    s.punkt(S, z=8)
    s.text(S + P(-0.3, 0.05), r"$S$", anker="w")
    return s


@abbildung("gleichgewicht-kegel")
def gleichgewicht_kegel():
    s = Skizze("gleichgewicht-kegel")
    R, h = 0.65, 1.6

    def kegel(pts):
        s.verlauf(pts, c1=mische(KOERPER, (1, 1, 1), 0.5), c2=KOERPER_DUNKEL,
                  richtung=(1, -0.2), z=2)

    s.boden(P(-1.0, 0), P(1.0, 0))
    kegel([P(-R, 0), P(R, 0), P(0, h)])
    sp_kreis(s, P(0, h / 4))
    s.text(P(0, -0.3), r"stabil", anker="s")
    o = P(3.0, 0)
    s.boden(o + P(-1.0, 0), o + P(1.0, 0))
    kegel([o, o + P(R, h), o + P(-R, h)])
    sp_kreis(s, o + P(0, 3 * h / 4))
    s.text(o + P(0, -0.3), r"labil", anker="s")
    o = P(6.1, 0)
    s.boden(o + P(-1.3, 0), o + P(1.3, 0))
    L = np.hypot(R, h)
    spitze = o + P(-0.85, 0)
    rand = spitze + P(L, 0)
    a = np.arctan2(R, h)
    oben = spitze + L * np.cos(a) * geo.richtung(np.degrees(a)) / np.cos(a) \
        if False else None
    # Mantellinie auf dem Boden, Achse um den halben Öffnungswinkel geneigt
    achse = geo.richtung(np.degrees(a))
    m = spitze + h * achse
    rand2 = m + R * geo.normal(achse)
    kegel([spitze, rand, rand2])
    sp_kreis(s, spitze + 0.75 * h * achse)
    s.text(o + P(0, -0.3), r"indifferent", anker="s")
    return s


@abbildung("stabilitaet")
def stabilitaet():
    s = Skizze("stabilitaet")
    r = 0.21
    x = np.linspace(-1.3, 1.3, 80)
    for dx, y, lab, u in ((0, 0.55 * x * x, "stabil", r"$U''>0$"),
                          (3.8, 0.9 - 0.55 * x * x, "labil", r"$U''<0$"),
                          (7.6, 0.2 + 0 * x, "indifferent", r"$U''=0$")):
        s.linie(np.column_stack([x + dx, y]), farbe=BAHN, lw=LW_BAHN, z=3)
        y0 = y[40] if lab != "stabil" else 0.0
        kugel(s, P(dx, y0 + r), r, z=4)
        s.text(P(dx, -0.45), lab, anker="s")
        s.text(P(dx, -0.85), u, anker="s")
    return s


@abbildung("kippen")
def kippen():
    s = Skizze("kippen")
    for o, w, b, h, lab, farbe in ((P(0, 0), -15, 1.0, 1.6,
                                    "(a) Gleichgewicht", GESCHW),
                                   (P(4.8, 0), -38, 0.9, 2.4, "(b) kippt",
                                    KRAFT)):
        t = geo.richtung(w)
        s.boden(o - 1.6 * t, o + 1.8 * t)
        ecken, S, _, _ = klotz(s, o, b, h, winkel=w)
        s.linie([ecken[0], ecken[1]], farbe=farbe, lw=2.6, z=5)
        tief = min(ecken[0][1], ecken[1][1]) - 0.45
        s.hilfslinie([S, P(S[0], tief)], farbe=KRAFT)
        s.pfeil(S, S + P(0, -0.75), farbe=KRAFT, z=7)
        bes = object()
        s.linie([S + P(0.06, -0.45), S + P(0.95, -0.3)], farbe=KRAFT, lw=0.45,
                besitzer=bes)
        s.text(S + P(0.98, -0.3), r"$\vec F_G$", anker="e", farbe=KRAFT,
               besitzer=bes)
        s.punkt(S, z=8)
        s.text(o + P(0, -1.55), lab, anker="s")
    return s


@abbildung("ballerina")
def ballerina():
    from abb.figur import becken_fuer, figur, gelenke, schwerpunkt
    s = Skizze("ballerina")
    s.boden(P(-1.9, 0), P(2.0, 0))
    # Arabeske: Standbein senkrecht auf der Spitze, Rumpf nach vorn (links),
    # Spielbein nach hinten gestreckt
    pa = dict(rumpf=112, blick=-1, oberarm_v=168, unterarm_v=158,
              oberarm_h=35, unterarm_h=28, oberschenkel_v=-90,
              unterschenkel_v=-90, fuss_v=-90, oberschenkel_h=8,
              unterschenkel_h=8, fuss_h=8)
    H = 2.6
    g0 = gelenke((0.0, 0.0), pa, H)
    spitze = g0["zehe_v"] + P(0, -0.024 * H)
    S0 = schwerpunkt(g0)
    becken = P(-S0[0], -spitze[1])   # S senkrecht über der Fussspitze (x=0)
    g = figur(s, becken, pa, H=H, z=3)
    S = g["S"]
    s.hilfslinie([S, P(0, S[1] + 1.4)], farbe=KRAFT)
    # F_G im Schwerpunkt, F_N an der Fussspitze: dieselbe Senkrechte
    L = min(0.75, 0.45 * S[1])
    bg = s.pfeil(S, S + P(0, -L), farbe=KRAFT, z=7)
    s.text(S + P(-0.42, -0.5 * L), r"$\vec F_G$", anker="w", farbe=KRAFT,
           besitzer=bg)
    s.pfeil(P(0, 0), P(0, L), farbe=KRAFT, label=r"$\vec F_N$", wo="mitte",
            abstand=0.25, z=7)
    sp_kreis(s, S)
    s.text(S + P(0.32, 0.06), r"$S$", anker="e", farbe=KRAFT)
    return s


@abbildung("gelagert")
def gelagert():
    s = Skizze("gelagert")
    for x, dy, lab in ((0, -0.7, "stabil"), (3.2, 0.7, "labil"),
                       (6.4, 0, "indifferent")):
        M = P(x, dy)
        s.verlauf(geo.ellipse(M, 0.75, 1.05), c1=mische(KOERPER, (1, 1, 1),
                                                        0.5),
                  c2=KOERPER_DUNKEL, richtung=(0.4, -1), z=2)
        s.pfeil(M, M + P(0, -0.6), farbe=KRAFT, z=7)
        kreuz(s, M)
        s.flaeche(geo.kreis(P(x, 0), 0.07, n=30), farbe=(1, 1, 1),
                  kontur=TEXT, lw=0.9, z=10)
        s.text(P(x, -2.0), lab, anker="s")
    bes = object()
    s.linie([P(0.1, 0.04), P(1.02, 0.43)], farbe=TEXT, lw=0.45, besitzer=bes)
    s.text(P(1.05, 0.45), r"$D$", anker="e", besitzer=bes)
    s.text(P(0.18, -0.62), r"$S$", anker="e", farbe=KRAFT)
    return s


@abbildung("schwimmend")
def schwimmend():
    from shapely.geometry import Polygon as SPoly, box
    s = Skizze("schwimmend")
    w, hh, d, phi = 3.4, 1.2, 0.6, 18
    s.flaeche([P(-2.6, -1.9), P(2.6, -1.9), P(2.6, 0), P(-2.6, 0)],
              farbe=WASSER, kontur=None, z=0.5)
    ecken = [geo.drehe(p, -phi) for p in (P(-w / 2, -d), P(w / 2, -d),
                                          P(w / 2, hh - d), P(-w / 2, hh - d))]
    s.verlauf(ecken, c1=mische(KOERPER, (1, 1, 1), 0.4), c2=KOERPER_DUNKEL,
              richtung=(0.4, -1), z=2)
    unter = SPoly(ecken).intersection(box(-5, -5, 5, 0))
    ein = np.array(unter.exterior.coords)
    s.flaeche(ein, farbe=mische(ORT, (1, 1, 1), 0.55), kontur=None, z=2.2,
              alpha=0.55)
    s.linie([P(-2.6, 0), P(2.6, 0)], farbe=mische(ORT, (1, 1, 1), 0.3),
            lw=0.7, z=2.4)
    S = geo.drehe(P(0, hh / 2 - d), -phi)
    Se = np.array(unter.centroid.coords[0])
    # Wirkungslinien: F_A greift im Schwerpunkt der verdrängten Flüssigkeit
    # an, seitlich versetzt zu S -> Kräftepaar
    s.hilfslinie([S + P(0, 0.9), S + P(0, -1.5)])
    s.hilfslinie([Se + P(0, -0.5), Se + P(0, 1.45)])
    s.pfeil(S, S + P(0, -1.3), farbe=KRAFT, label=r"$\vec F_G$", wo="ende",
            z=7)
    s.pfeil(Se, Se + P(0, 1.3), farbe=KRAFT, label=r"$\vec F_\tx{A}$",
            wo="ende", z=7)
    s.punkt(S, z=8)
    s.text(S + P(-0.08, 0.08), r"$S$", anker="nw")
    s.punkt(Se, farbe=ORT, z=8)
    bes = object()
    s.linie([Se, P(2.0, -1.3)], farbe=ORT, lw=0.45, besitzer=bes)
    s.text(P(2.05, -1.3), r"$S_\tx{ein}$", anker="e", farbe=ORT, besitzer=bes)
    s.drehpfeil(S, 1.9, 22, 52, farbe=DREH, z=7)
    s.text(S + 2.0 * geo.richtung(36), r"rückstellendes $\vec M$",
           anker="e", farbe=DREH)
    return s


@abbildung("schwimmzylinder")
def schwimmzylinder():
    s = Skizze("schwimmzylinder")
    s.flaeche([P(-1.4, -2.2), P(1.4, -2.2), P(1.4, 0), P(-1.4, 0)],
              farbe=WASSER, kontur=None, z=0.5)
    s.verlauf([P(-0.6, -1.5), P(0.6, -1.5), P(0.6, 0.9), P(-0.6, 0.9)],
              c1=mische(KOERPER, (1, 1, 1), 0.45), c2=KOERPER_DUNKEL,
              richtung=(1, 0), z=2)
    s.flaeche([P(-0.6, -1.5), P(0.6, -1.5), P(0.6, 0), P(-0.6, 0)],
              farbe=mische(ORT, (1, 1, 1), 0.55), kontur=None, z=2.2,
              alpha=0.5)
    s.linie([P(-1.4, 0), P(1.4, 0)], farbe=mische(ORT, (1, 1, 1), 0.3),
            lw=0.7, z=2.4)
    s.mass(P(0.85, -1.5), P(0.85, 0), r"$d_a$", anker="e")
    s.mass(P(-0.85, -1.5), P(-0.85, 0.9), r"$l$", anker="w")
    s.text(P(0, -2.4), r"(a) aufrecht", anker="s")
    o = P(4.4, 0)
    R, dl = 1.1, 0.75
    M = o + P(0, R - dl)
    s.flaeche([o + P(-1.8, -2.2), o + P(1.8, -2.2), o + P(1.8, 0),
               o + P(-1.8, 0)], farbe=WASSER, kontur=None, z=0.5)
    kugel(s, M, R, z=2)
    a = np.degrees(np.arccos((R - dl) / R))
    seg = geo.kreis(M, R, -90 - a, -90 + a, 60)
    s.flaeche(seg, farbe=mische(ORT, (1, 1, 1), 0.55), kontur=None, z=2.2,
              alpha=0.5)
    s.linie([o + P(-1.8, 0), o + P(1.8, 0)],
            farbe=mische(ORT, (1, 1, 1), 0.3), lw=0.7, z=2.4)
    s.pfeil(M + P(0, -R - 0.3), M + P(0, R + 0.4), farbe=HILF, lw=LW_ACHSE,
            klein=True, label=r"$z$", z=4)
    s.punkt(M, z=8)
    s.linie([M, M + R * geo.richtung(135)], farbe=TEXT, lw=0.6, z=5)
    s.text(M + (R + 0.08) * geo.richtung(135), r"$R$", anker="nw")
    s.mass(o + P(1.35, -dl), o + P(1.35, 0), r"$d_l$", anker="e")
    s.text(o + P(0, -2.4), r"(b) liegend (Querschnitt)", anker="s")
    return s


@abbildung("wurf-starr")
def wurf_starr():
    s = Skizze("wurf-starr")
    f = lambda x: 0.2 + 0.8 * x - 0.1 * x * x  # noqa: E731
    x = np.linspace(0, 8.3, 120)
    s.hilfslinie(np.column_stack([x, f(x)]))
    for x0, w in ((0.4, 110), (2.8, 165), (5.2, 220), (7.6, 275)):
        M = P(x0, f(x0))
        t = geo.richtung(w)
        n = geo.normal(t)
        ecken = [M - 0.55 * t - 0.14 * n, M + 0.55 * t - 0.14 * n,
                 M + 0.55 * t + 0.14 * n, M - 0.55 * t + 0.14 * n]
        s.verlauf(ecken, c1=mische(KOERPER, (1, 1, 1), 0.4),
                  c2=KOERPER_DUNKEL, richtung=(0.3, -1), z=3)
        kugel(s, M + 0.3 * t, 0.07, farbe=KONTUR, kontur=None, z=4)
        kreuz(s, M, d=0.06, farbe=TEXT, lw=0.9)
    s.drehpfeil(P(2.8, f(2.8)), 0.8, 40, 125, farbe=DREH, z=6)
    s.text(P(3.6, 2.5), r"$\vec\omega$", anker="c", farbe=DREH)
    s.pfeil(P(0.4, f(0.4)), P(1.4, f(0.4) + 0.72), farbe=GESCHW,
            label=r"$\vec v_S$", z=7)
    s.pfeil(P(8.6, 1.6), P(8.6, 0.8), farbe=BESCHL, label=r"$\vec g$",
            wo="mitte", z=7)
    s.text(P(2.2, 0.4), r"Bahn von $S$", anker="c", farbe=HILF)
    return s


GRAU = mische(TEXT, (1, 1, 1), 0.35)


def achse_dreh(s, p, q, label=None, farbe=DREH, lw=1.1, strich=None):
    s.linie([p, q], farbe=farbe, lw=lw, strich=strich, z=5)
    if label:
        s.text(np.asarray(q) + P(0, 0.08), label, anker="n", farbe=farbe)


@abbildung("traegheitsmoment")
def traegheitsmoment():
    s = Skizze("traegheitsmoment")
    blob(s, [P(-1.3, 0.2), P(-0.6, 1.4), P(0.9, 1.6), P(2.2, 0.8),
             P(1.8, -0.9), P(0.2, -1.3), P(-1.1, -0.8)])
    achse_dreh(s, P(0, -2.0), P(0, 2.3), r"$A$")
    s.drehpfeil(P(0, 1.95), 0.4, -10, 250, ry=0.13, farbe=DREH, z=6)
    s.text(P(0.5, 2.05), r"$\omega$", anker="e", farbe=DREH)
    dm = P(1.35, 0.35)
    s.flaeche([dm + P(-0.1, -0.1), dm + P(0.1, -0.1), dm + P(0.1, 0.1),
               dm + P(-0.1, 0.1)], farbe=ORT, kontur=None, z=6)
    s.text(dm + P(0.14, 0.05), r"$\dd m$", anker="e")
    s.pfeil(P(0, 0.35), dm + P(-0.12, 0), farbe=ORT, lw=0.8, klein=True,
            beide=True, label=r"$r_\perp$", wo="mitte", z=6)
    return s


def _stuhlperson(s, o, arme):
    from abb.figur import POSE_SITZEN, figur, pose
    o = np.asarray(o, float)
    s.linie([o, o + P(0, 0.32)], farbe=KONTUR, lw=1.4, z=2)
    s.linie([o + P(-0.45, 0), o + P(0.45, 0)], farbe=KONTUR, lw=1.4, z=2)
    s.verlauf([o + P(-0.4, 0.32), o + P(0.4, 0.32), o + P(0.4, 0.45),
               o + P(-0.4, 0.45)], c1=KOERPER, c2=KOERPER_DUNKEL,
              richtung=(0, -1), z=2)
    H = 1.75
    ps = pose(POSE_SITZEN, **arme)
    return figur(s, o + P(-0.05, 0.45 + 0.04 * H + 0.01), ps, H=H, z=4)


@abbildung("drehstuhl")
def drehstuhl():
    s = Skizze("drehstuhl")
    g = _stuhlperson(s, P(0, 0), dict(oberarm_v=-35, unterarm_v=5,
                                      oberarm_h=-40, unterarm_h=0))
    R = g["hand_v"] + P(0.1, 0)
    s.verlauf(geo.ellipse(R, 0.12, 0.5), c1=mische(KOERPER, (1, 1, 1), 0.4),
              c2=KOERPER_DUNKEL, richtung=(1, 0), z=6)
    s.pfeil(R + P(0.12, 0), R + P(1.0, 0), farbe=DREH,
            label=r"$\vec L_\tx{Rad}$", z=6)
    s.text(P(0.6, -0.3), r"(a) vorher: $L_z = 0$", anker="s")
    o = P(5.3, 0)
    g = _stuhlperson(s, o, dict(oberarm_v=40, unterarm_v=75, oberarm_h=45,
                                unterarm_h=80))
    R = g["hand_v"] + P(0.05, 0.1)
    s.verlauf(geo.ellipse(R, 0.5, 0.12), c1=mische(KOERPER, (1, 1, 1), 0.4),
              c2=KOERPER_DUNKEL, richtung=(0, -1), z=6)
    s.pfeil(R + P(0, 0.12), R + P(0, 0.95), farbe=DREH,
            label=r"$\vec L_\tx{Rad}$", wo="mitte-r", z=6)
    s.pfeil(o + P(-1.0, 1.3), o + P(-1.0, 0.4), farbe=DREH,
            label=r"$\vec L_\tx{Person}$", wo="mitte-r", abstand=0.2, z=6)
    # L_Person nach unten: von oben gesehen im Uhrzeigersinn, vorne nach links
    s.drehpfeil(o + P(0, 0.2), 0.62, 340, 200, ry=0.16, farbe=DREH, z=6)
    s.text(o + P(0.6, -0.3), r"(b) nachher: $\vec L_\tx{Person} = "
           r"-\vec L_\tx{Rad}$", anker="s")
    return s


@abbildung("zylinder-dv")
def zylinder_dv():
    from abb import raum
    s = Skizze("zylinder-dv")
    ans = raum.Ansicht(el=22)
    k = 1.5

    def p(r, phi, z):
        a = np.radians(phi)
        return ans.p(k * r * np.cos(a), k * r * np.sin(a), k * z)

    s.pfeil(p(0, 0, -0.2), p(0, 0, 2.6), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$z$", z=4)
    ra, rb, pa, pb, za, zb = 1.0, 1.75, -55, -15, 0.0, 0.7
    w = np.linspace(pa, pb, 20)
    oben = np.vstack([[p(ra, x, zb) for x in w], [p(rb, x, zb) for x in w[::-1]]])
    aussen = np.vstack([[p(rb, x, za) for x in w], [p(rb, x, zb) for x in w[::-1]]])
    seite = [p(ra, pa, za), p(rb, pa, za), p(rb, pa, zb), p(ra, pa, zb)]
    s.verlauf(aussen, c1=mische(ORT, (1, 1, 1), 0.55),
              c2=mische(ORT, (1, 1, 1), 0.35), richtung=(1, 0), z=3)
    s.verlauf(seite, c1=mische(ORT, (1, 1, 1), 0.7),
              c2=mische(ORT, (1, 1, 1), 0.55), richtung=(1, 0), z=3)
    s.verlauf(oben, c1=mische(ORT, (1, 1, 1), 0.85),
              c2=mische(ORT, (1, 1, 1), 0.7), richtung=(1, 0), z=3.2)
    # Grundfläche: Radius r zum inneren Eckpunkt des Elements
    s.hilfslinie([p(0, 0, 0), p(ra, pa, 0)])
    s.hilfslinie([p(0, 0, 0), p(ra, pb, 0)])
    s.hilfslinie([p(ra, x, 0) for x in np.linspace(pb, pa + 330, 200)])
    s.pfeil(p(0, 0, za), p(ra, pa, za), farbe=ORT, label=r"$r$",
            wo="mitte-r", abstand=0.04, z=5)
    # dr: radiale Dicke, dz: Höhe, r dphi: Bogen
    s.mass(p(ra, pa, za), p(rb, pa, za), r"$\dd r$", versatz=-0.3)
    s.mass(p(rb, pb, za), p(rb, pb, zb), r"$\dd z$", versatz=-0.3)
    # r dphi: Bogenmass unter der äusseren Unterkante
    dzb = 0.28
    bog = np.array([p(rb, x, za) for x in np.linspace(pa, pb, 40)])
    bog = bog - P(0, dzb)
    bm = object()
    s.linie(bog[2:-2], farbe=TEXT, lw=LW_MASS, besitzer=bm, kappe="butt")
    for e, f in ((bog[0], bog[3]), (bog[-1], bog[-4])):
        s.pfeil(f, e, farbe=TEXT, lw=LW_MASS, klein=True, besitzer=bm)
    for x in (pa, pb):
        s.linie([p(rb, x, za) - P(0, 0.05), p(rb, x, za) - P(0, dzb + 0.08)],
                farbe=HILF, lw=LW_MASS, besitzer=bm, kappe="butt")
    s.text(bog[20] + P(0.05, -0.08), r"$r\,\dd\varphi$", anker="se",
           besitzer=bm)
    s.text(p(2.3, 20, 1.6), r"$\dd V = r\,\dd r\,\dd\varphi\,\dd z$",
           anker="e")
    return s


@abbildung("ring-zylinder")
def ring_zylinder():
    s = Skizze("ring-zylinder")
    s.text(P(-1.9, 1.75), r"(a)", anker="e")
    s.hilfslinie([P(0, -1.1), P(0, 0)])
    hinten = geo.ellipse(P(0, 0), 1.5, 0.42, 0, 180, 60)
    vorne = geo.ellipse(P(0, 0), 1.5, 0.42, 180, 360, 60)
    s.linie(hinten, farbe=mische(KONTUR, (1, 1, 1), 0.3), lw=3.0, z=2)
    s.mass(P(0, 0), P(1.5, 0), r"$R$", anker="n")
    s.linie(vorne, farbe=KONTUR, lw=3.0, z=6)
    s.pfeil(P(0, 0), P(0, 1.5), farbe=DREH, label=r"$\vec\omega$", z=5)
    s.punkt(P(0, 0))
    s.text(P(1.55, -0.3), r"$m$", anker="e")
    o = P(4.0, 0)
    R, ex, L = 0.75, 0.25, 3.6
    s.text(o + P(-0.6, 1.75), r"(b)", anker="e")
    mantel = np.vstack([[o + P(0, R), o + P(L, R)],
                        geo.ellipse(o + P(L, 0), ex, R, 90, -90, 40),
                        [o + P(0, -R)]])
    s.verlauf(mantel, c1=mische(KOERPER, (1, 1, 1), 0.55),
              c2=KOERPER_DUNKEL, richtung=(0, -1), z=2)
    s.flaeche(geo.ellipse(o, ex, R, n=60), farbe=mische(KOERPER, (1, 1, 1),
                                                        0.75),
              kontur=KONTUR, z=3)
    s.hilfslinie([o + P(-0.6, 0), o + P(L, 0)])
    s.pfeil(o + P(L, 0), o + P(L + 1.1, 0), farbe=DREH,
            label=r"$\vec\omega$", z=5)
    s.mass(o, o + P(0, R), r"$R$", versatz=0.55, anker="w")
    s.mass(o + P(0, -R - 0.3), o + P(L, -R - 0.3), r"$l$", anker="s")
    return s


@abbildung("stab")
def stab():
    s = Skizze("stab")
    s.verlauf([P(0, -0.12), P(4, -0.12), P(4, 0.12), P(0, 0.12)],
              c1=mische(KOERPER, (1, 1, 1), 0.4), c2=KOERPER_DUNKEL,
              richtung=(0, -1), z=2)
    achse_dreh(s, P(0, -1.0), P(0, 1.1), r"$\tfrac13 ml^2$")
    achse_dreh(s, P(2, -1.0), P(2, 1.1), r"$\tfrac1{12} ml^2$")
    s.mass(P(0, -0.5), P(4, -0.5), None)
    s.text(P(3.0, -0.6), r"$l$", anker="s")
    s.flaeche([P(2.95, -0.12), P(3.15, -0.12), P(3.15, 0.12), P(2.95, 0.12)],
              farbe=ORT, kontur=None, z=3)
    s.text(P(3.3, 0.2), r"$\dd m = \rho A\,\dd r$", anker="n")
    return s


@abbildung("i-omega")
def i_omega():
    s = Skizze("i-omega")
    s.linie([P(0, -1.3), P(0, 1.45)], farbe=KONTUR, lw=1.2, z=2)
    s.verlauf([P(-0.3, -0.1), P(0.3, -0.1), P(0.3, 0.25), P(-0.3, 0.25)],
              c1=METALL_H, c2=METALL_D, richtung=(1, 0), z=3)
    bd = s.mass(P(-0.3, -0.35), P(0.3, -0.35), None)
    s.text(P(0.4, -0.35), r"$d$", anker="e", besitzer=bd)
    s.verlauf([P(-2.8, 0.32), P(2.8, 0.32), P(2.8, 0.44), P(-2.8, 0.44)],
              c1=mische(KOERPER, (1, 1, 1), 0.4), c2=KOERPER_DUNKEL,
              richtung=(0, -1), z=3)
    for x in (-2.1, 2.1):
        s.verlauf([P(x - 0.25, 0.18), P(x + 0.25, 0.18), P(x + 0.25, 0.58),
                   P(x - 0.25, 0.58)], c1=mische(ORT, (1, 1, 1), 0.65),
                  c2=mische(ORT, (1, 1, 1), 0.35), richtung=(1, -0.5), z=4)
    s.text(P(-2.1, 0.66), r"$m_1$", anker="n")
    s.text(P(2.4, 0.62), r"$m_1$", anker="e")
    s.hilfslinie([P(2.1, 0.62), P(2.1, 1.55)])
    s.mass(P(0, 1.45), P(2.1, 1.45), r"$r$", anker="n")
    s.drehpfeil(P(0, 0.95), 0.55, 200, 340, ry=0.17, farbe=DREH, z=6)
    s.text(P(-0.6, 0.82), r"$\alpha$", anker="w", farbe=DREH)
    s.linie([P(0.3, 0.07), P(3.6, 0.07)], farbe=TEXT, lw=0.6, z=2)
    kugel(s, P(3.6, -0.13), 0.2, farbe=METALL, z=3)
    s.linie([P(3.8, -0.13), P(3.8, -1.1)], farbe=TEXT, lw=0.6, z=2)
    s.verlauf([P(3.6, -1.55), P(4.0, -1.55), P(4.0, -1.1), P(3.6, -1.1)],
              c1=mische(KRAFT, (1, 1, 1), 0.75), c2=mische(KRAFT, (1, 1, 1),
                                                           0.45),
              richtung=(1, -0.5), z=3)
    s.text(P(4.08, -1.32), r"$m_2$", anker="e")
    s.hilfslinie([P(3.4, -1.55), P(4.9, -1.55)])
    s.hilfslinie([P(3.4, -2.45), P(4.9, -2.45)])
    s.mass(P(4.7, -1.55), P(4.7, -2.45), r"$\Delta h$", anker="e")
    s.pfeil(P(3.8, -1.62), P(3.8, -2.32), farbe=KRAFT,
            label=r"$m_2\vec g$", wo="mitte-r", z=7)
    return s


@abbildung("steiner")
def steiner():
    s = Skizze("steiner")
    blob(s, [P(-1.3, 0.2), P(-0.6, 1.4), P(0.9, 1.6), P(1.6, 0.8),
             P(1.4, -0.9), P(0.2, -1.3), P(-1.1, -0.8)])
    S = P(0.2, 0.15)
    achse_dreh(s, S + P(0, -2.0), S + P(0, 2.1), r"$I_S$")
    achse_dreh(s, P(-2.2, -1.85), P(-2.2, 2.25), r"$I_A$",
               farbe=DREH_HELL, strich=(0, (4, 2)))
    s.mass(P(-2.2, -1.5), P(S[0], -1.5), r"$a$", anker="s")
    kreuz(s, S)
    s.text(S + P(0.12, 0.1), r"$S$", anker="ne", farbe=KRAFT)
    s.text(P(2.4, 0.2), r"$I_A = I_S + m a^2$", anker="e")
    return s


@abbildung("kardanisch")
def kardanisch():
    s = Skizze("kardanisch")
    s.verlauf([P(-2.0, -2.2), P(2.0, -2.2), P(2.0, -1.95), P(-2.0, -1.95)],
              c1=METALL_H, c2=METALL_D, richtung=(0, -1), z=1)
    for x in (-1.75, 1.75):
        s.linie([P(x, -1.95), P(x, 0)], farbe=KONTUR, lw=1.6, z=2)
    s.hilfslinie([P(-1.75, 0), P(1.75, 0)])
    s.linie(geo.kreis(P(0, 0), 1.55), farbe=ORT, lw=2.2, z=3)
    s.linie(geo.ellipse(P(0, 0), 0.55, 1.15), farbe=GESCHW, lw=2.2, z=4)
    for q in (P(-1.55, 0), P(1.55, 0), P(0, 1.15), P(0, -1.15)):
        s.punkt(q, z=8)
    L = P(1.05, -0.35)
    s.hilfslinie([-0.67 * L, 0.67 * L])
    s.verlauf(geo.ellipse(P(0, 0), 0.25, 0.72, drehung=-18),
              c1=mische(DREH, (1, 1, 1), 0.75), c2=mische(DREH, (1, 1, 1),
                                                         0.45),
              richtung=(1, -0.3), z=5)
    s.pfeil(P(0, 0), L, farbe=DREH, label=r"$\vec L$", z=6)
    s.punkt(P(0, 0), z=8)
    s.text(P(-1.3, 1.5), r"äusserer Ring", anker="w", farbe=ORT)
    s.text(P(1.3, 1.5), r"innerer Ring", anker="e", farbe=GESCHW)
    s.text(P(0, -2.3), r"Sockel", anker="s")
    return s


@abbildung("hauptachsen")
def hauptachsen():
    from abb import raum
    s = Skizze("hauptachsen")
    ans = raum.Ansicht(art="kavalier", k=0.55, psi=35)
    a, b, c = 0.95, 1.4, 2.0
    q = lambda x, y, z: ans.p(x, y, z)  # noqa: E731
    A, B, C, D = q(-a, -b, -c), q(a, -b, -c), q(a, b, -c), q(-a, b, -c)
    E, F, G, H = q(-a, -b, c), q(a, -b, c), q(a, b, c), q(-a, b, c)
    for poly, t in (([A, B, F, E], 0.45), ([B, C, G, F], 0.15),
                    ([E, F, G, H], 0.65)):
        s.flaeche(poly, farbe=mische(KOERPER, (1, 1, 1), t), kontur=None,
                  z=1, alpha=0.6)
    for pp in ([A, B, C], [B, F], [E, F, G, H, E, A], [C, G]):
        s.linie(pp, farbe=KONTUR, lw=0.8, z=2)
    for pp in ([A, D, C], [D, H]):
        s.linie(pp, farbe=KONTUR, lw=0.5, strich=(0, (3, 2)), z=2)
    O = q(0, 0, 0)
    for e, lab in (((1.9, 0, 0), r"$I_1$"), ((0, 3.7, 0), r"$I_2$"),
                   ((0, 0, 2.8), r"$I_3$")):
        s.pfeil(O, q(*e), farbe=DREH, label=lab, z=6)
    s.punkt(O, z=8)
    s.text(q(-a, -b, 0) + P(-0.1, 0), r"$c$", anker="w")
    s.text(q(0, -b, -c) + P(0, -0.1), r"$a$", anker="s")
    s.text(q(a, 0, -c) + P(0.1, -0.1), r"$b$", anker="se")
    return s


@abbildung("kreisel")
def kreisel():
    s = Skizze("kreisel")
    s.hilfslinie(geo.ellipse(P(0, 0), 2.0, 0.5), farbe=GESCHW)
    s.drehpfeil(P(0, 0), 2.0, 0, 70, ry=0.5, farbe=GESCHW, z=6)
    s.text(P(-0.6, 0.62), r"Präzession $\omega_\tx{P}$", anker="n",
           farbe=GESCHW)
    s.boden(P(-0.6, -2.0), P(0.6, -2.0))
    s.linie([P(0, -2.0), P(0, 0)], farbe=KONTUR, lw=1.6, z=2)
    s.linie([P(0, 0), P(2.5, 0)], farbe=KONTUR, lw=1.3, z=3)
    S = P(2.0, 0)
    s.verlauf(geo.ellipse(S, 0.22, 1.0), c1=mische(KOERPER, (1, 1, 1), 0.5),
              c2=KOERPER_DUNKEL, richtung=(1, -0.3), z=4)
    s.pfeil(P(2.22, 0), P(3.8, 0), farbe=DREH, lw=1.6, label=r"$\vec L$",
            z=6)
    s.pfeil(S, S + P(0, -1.5), farbe=KRAFT, label=r"$\vec F_G$", z=7)
    s.mass(P(0, -0.75), P(2.0, -0.75), r"$d$", anker="s")
    s.flaeche(geo.kreis(P(0, 0), 0.15, n=40), farbe=(1, 1, 1), kontur=DREH,
              lw=0.9, z=8)
    for a, b in ((P(-0.1, -0.1), P(0.1, 0.1)), (P(-0.1, 0.1), P(0.1, -0.1))):
        s.linie([a, b], farbe=DREH, lw=0.9, z=9)
    s.text(P(-0.3, -1.05), r"$\vec M = \vec r_S\times\vec F_G$", anker="w",
           farbe=DREH)
    s.text(P(-0.3, -1.6), r"(in die Ebene hinein)", anker="w", farbe=DREH)
    return s


def rad(s, M, R, z=2, speichen=0.0, n_speichen=8):
    kugel(s, M, R, farbe=KOERPER, z=z)
    for k in range(n_speichen):
        s.linie([M, M + R * geo.richtung(speichen + k * 360 / n_speichen)],
                farbe=mische(KONTUR, (1, 1, 1), 0.65), lw=0.4, z=z + 0.6)
    s.punkt(M, z=z + 1)


def kontakt(s, p):
    s.punkt(p, farbe=KRAFT, r=0.06, z=9)


@abbildung("rollbedingung")
def rollbedingung():
    s = Skizze("rollbedingung")
    R, dphi = 0.9, 150
    dx = R * np.radians(dphi)
    s.boden(P(-1.3, -R), P(dx + 1.5, -R))
    rad(s, P(0, 0), R)
    kontakt(s, P(0, -R))
    s.text(R * geo.richtung(135) + P(-0.05, 0.05), r"$t_1$", anker="nw")
    M2 = P(dx, 0)
    rad(s, M2, R, speichen=-dphi)
    s.linie(geo.kreis(M2, R, -90, -90 - dphi, 60), farbe=GESCHW, lw=2.6,
            z=4)
    s.winkelbogen(M2, -90, -90 - dphi, r=0.28) if False else None
    s.linie(geo.kreis(M2, 0.28, -90 - dphi, -90, 40), farbe=TEXT, lw=0.5,
            z=5)
    s.text(M2 + 0.52 * geo.richtung(-90 - dphi / 2), r"$\Delta\varphi$",
           anker="c", halo=True)
    s.linie([M2, M2 + R * geo.richtung(-90)], farbe=TEXT, lw=0.7, z=5)
    s.linie([M2, M2 + R * geo.richtung(-90 - dphi)], farbe=TEXT, lw=0.7, z=5)
    kontakt(s, M2 + R * geo.richtung(-90 - dphi))
    s.text(M2 + R * geo.richtung(45) + P(0.05, 0.05), r"$t_2$", anker="ne")
    s.linie([P(0, -R), P(dx, -R)], farbe=GESCHW, lw=2.6, z=4)
    s.text(P(dx / 2, -R - 0.3), r"$\Delta s$", anker="s", farbe=GESCHW)
    s.hilfslinie([P(0, 0), P(0, R + 0.75)])
    s.hilfslinie([M2, M2 + P(0, R + 0.75)])
    s.mass(P(0, R + 0.55), P(dx, R + 0.55),
           r"$\Delta x_S = R\,\Delta\varphi = \Delta s$", anker="n")
    s.mass(P(-1.05, 0), P(-1.05, -R), r"$R$", anker="w")
    return s


@abbildung("rollen")
def rollen():
    s = Skizze("rollen")
    k = 0.85
    R = 1.0 * k
    v = 0.9 * k
    for x, titel in ((0, "Translation"), (4.2 * k, "Rotation"),
                     (8.4 * k, "Rollen")):
        s.boden(P(x - 1.4 * k, -R), P(x + 1.4 * k, -R))
        rad(s, P(x, 0), R, n_speichen=0)
        s.text(P(x, -R - 0.3), titel, anker="s")
    for y in (R, 0, -R):
        s.pfeil(P(0, y), P(v, y), farbe=GESCHW, z=7)
    s.text(P(R + 0.08, 0), r"$\vec v_S$", anker="e", farbe=GESCHW)
    o = P(4.2 * k, 0)
    s.pfeil(o + P(0, R), o + P(v, R), farbe=GESCHW, label=r"$\omega R$", z=7)
    s.pfeil(o + P(0, -R), o + P(-v, -R), farbe=GESCHW, z=7)
    s.drehpfeil(o, 0.4, 30, -240, farbe=DREH, z=7)
    s.text(P(2.1 * k, 0), r"$+$", anker="c", groesse=14)
    s.text(P(6.3 * k, 0), r"$=$", anker="c", groesse=14)
    o = P(8.4 * k, 0)
    s.hilfslinie([o + P(0, -R), o + P(2 * v, R)])
    s.pfeil(o + P(0, R), o + P(2 * v, R), farbe=GESCHW, label=r"$2v_S$", z=7)
    bv = s.pfeil(o, o + P(v, 0), farbe=GESCHW, z=7)
    s.text(o + P(0.22, 0.08), r"$v_S$", anker="n", farbe=GESCHW, besitzer=bv)
    kontakt(s, o + P(0, -R))
    bes = object()
    s.linie([o + P(0.08, -R + 0.03), o + P(0.95, -R + 0.22)], farbe=KRAFT,
            lw=0.45, besitzer=bes)
    s.text(o + P(0.98, -R + 0.22), r"$v=0$", anker="e", farbe=KRAFT,
           besitzer=bes)
    return s


@abbildung("rollfaelle")
def rollfaelle():
    s = Skizze("rollfaelle")
    R, v = 1.0, 0.6
    plaetze = {"i": P(0, 0), "ii": P(6.4, 0), "iii": P(0, -4.4),
               "iv": P(6.4, -4.4)}
    titel = {"i": "(i) Gleiten", "ii": "(ii) Durchdrehen",
             "iii": "(iii) Rollen", "iv": "(iv) Rollen mit Rutschen"}
    for k, o in plaetze.items():
        s.boden(o + P(-1.6, -R), o + P(2.4, -R))
        rad(s, o, R, n_speichen=0)
        kontakt(s, o + P(0, -R))
        s.text(o + P(0.4, -R - 0.75), titel[k], anker="s")
    o = plaetze["i"]
    s.pfeil(o + P(0, R), o + P(v, R), farbe=GESCHW, label=r"$v_S$", z=7)
    s.pfeil(o, o + P(v, 0), farbe=GESCHW, label=r"$v_S$", wo="mitte", z=7)
    s.pfeil(o + P(0, -R), o + P(v, -R), farbe=GESCHW, z=7)
    s.text(o + P(0, R + 0.12), r"$\omega = 0$", anker="n")
    o = plaetze["ii"]
    s.pfeil(o + P(0, R), o + P(v, R), farbe=GESCHW, label=r"$\omega R$", z=7)
    bw = s.pfeil(o + P(0, -R), o + P(-1.25 * v, -R), farbe=GESCHW, z=7)
    s.text(o + P(-0.62 * v, -R - 0.32), r"$\omega R$", anker="s",
           farbe=GESCHW, besitzer=bw)
    s.drehpfeil(o, 0.45, 150, -150, farbe=DREH, z=7)
    s.text(o + P(0, R + 0.12), r"$v_S = 0$", anker="n")
    o = plaetze["iii"]
    Pk = o + P(0, -R)
    for q in (P(0, R), P(0, 0), P(R, 0), P(-R, 0)):
        s.hilfslinie([Pk, o + q])
    for q, vv in ((P(0, R), P(2 * v, 0)), (P(0, 0), P(v, 0)),
                  (P(R, 0), P(v, -v)), (P(-R, 0), P(v, v))):
        s.rechter_winkel(o + q, Pk - (o + q), vv, s=0.13)
    s.pfeil(o + P(0, R), o + P(2 * v, R), farbe=GESCHW, label=r"$2v_S$", z=7)
    s.pfeil(o, o + P(v, 0), farbe=GESCHW, label=r"$v_S$", wo="mitte", z=7)
    s.pfeil(o + P(R, 0), o + P(R + v, -v), farbe=GESCHW,
            label=r"$\sqrt2\,v_S$", wo="mitte", z=7)
    s.pfeil(o + P(-R, 0), o + P(-R + v, v), farbe=GESCHW, z=7)
    s.text(o + P(-R - 0.1, 0), r"$\sqrt2\,v_S$", anker="w", farbe=GESCHW)
    s.text(o + P(0, -R - 0.32), r"$P$: $v = 0$", anker="s", farbe=KRAFT)
    o = plaetze["iv"]
    s.pfeil(o + P(0, R), o + P(2.0 * v, R), farbe=GESCHW,
            label=r"$v_S + \omega R$", z=7)
    s.pfeil(o, o + P(0.67 * v, 0), farbe=GESCHW, label=r"$v_S$", wo="mitte",
            z=7)
    s.pfeil(o + P(0, -R), o + P(-0.67 * v, -R), farbe=KRAFT, z=7)
    s.text(o + P(0, -R - 0.32), r"$v_S - \omega R < 0$", anker="s",
           farbe=KRAFT)
    s.text(o + P(0, R + 0.12), r"$\omega R > v_S$", anker="n")
    return s


@abbildung("raupe")
def raupe():
    s = Skizze("raupe")
    h = 0.35
    s.boden(P(-2.2, -h - 0.05), P(3.6, -h - 0.05))
    s.verlauf([P(-1.35, 0.45), P(0.95, 0.45), P(0.95, 0.95), P(-1.35, 0.95)],
              c1=mische(KOERPER, (1, 1, 1), 0.3), c2=KOERPER_DUNKEL,
              richtung=(0.3, -1), z=2)
    s.verlauf([P(-0.95, 0.95), P(0.05, 0.95), P(0.05, 1.65), P(-0.95, 1.65)],
              c1=mische(KOERPER, (1, 1, 1), 0.3), c2=KOERPER_DUNKEL,
              richtung=(0.3, -1), z=2)
    s.flaeche([P(-0.75, 1.1), P(-0.15, 1.1), P(-0.15, 1.5), P(-0.75, 1.5)],
              farbe=mische(ORT, (1, 1, 1), 0.8), kontur=KONTUR, lw=0.6, z=3)
    for x in (-1.2, 1.2):
        kugel(s, P(x, 0), 0.28, farbe=METALL, z=3)
    for x in (-0.4, 0.4):
        kugel(s, P(x, -0.1), 0.17, farbe=METALL, z=3)
    kette = np.vstack([geo.kreis(P(1.2, 0), h, -90, 90, 30),
                       geo.kreis(P(-1.2, 0), h, 90, 270, 30)])
    s.linie(np.vstack([kette, kette[:1]]), farbe=mische(DREH, (1, 1, 1), 0.2),
            lw=2.8, z=4)
    s.punkt(P(-0.45, 1.3), farbe=GESCHW, r=0.06, z=6)
    s.punkt(P(0.15, -h), farbe=BESCHL, r=0.07, z=6)
    s.punkt(P(1.15, h), farbe=ORT_HELL, r=0.07, z=6)
    s.pfeil(P(-0.45, 1.95), P(0.55, 1.95), farbe=GESCHW,
            label=r"$v_\tx{Raupe} = v_S$", z=7)
    s.pfeil(P(1.25, h), P(3.25, h), farbe=GESCHW,
            label=r"$v_\tx{oben} = 2v_S$", z=7)
    s.text(P(0.15, -0.7), r"$v_\tx{unten} = 0$", anker="s",
           farbe=GESCHW)
    return s


@abbildung("reifen")
def reifen():
    s = Skizze("reifen")
    R = 1.3
    a = 22.6
    yb = -R * np.cos(np.radians(a))
    for x, titel, hs in ((0, "(a) stehend", (0.3, 0.5, 0.6, 0.5, 0.3)),
                         (4.6, "(b) rollend", (0.12, 0.25, 0.42, 0.62, 0.5))):
        o = P(x, 0)
        s.boden(o + P(-1.8, yb), o + P(1.8, yb))
        umriss = geo.kreis(o, R, -90 + a, 270 - a, 100)
        kugel_pts = np.vstack([umriss, umriss[:1]])
        s.verlauf(kugel_pts, c1=mische(KOERPER, (1, 1, 1), 0.5),
                  c2=KOERPER_DUNKEL, richtung=(0.4, -1), z=2)
        s.punkt(o, z=8)
        s.text(o + P(0, yb - 0.95), titel, anker="s")
        for dx, hh in zip((-0.4, -0.2, 0, 0.2, 0.4), hs):
            s.pfeil(o + P(dx, yb - hh - 0.2), o + P(dx, yb - 0.2),
                    farbe=KRAFT, lw=0.6, klein=True, z=7)
    s.text(P(0.55, yb - 0.6), r"$F_N$", anker="e", farbe=KRAFT)
    o = P(4.6, 0)
    s.pfeil(o, o + P(0.85, 0), farbe=GESCHW, label=r"$\vec v_S$",
            wo="mitte", z=7)
    s.drehpfeil(o, 0.7, 150, 75, farbe=DREH, z=7)
    s.text(o + P(0.55, yb - 0.65), r"$F_N$ vorn grösser", anker="e",
           farbe=KRAFT)
    return s


@abbildung("hantel-schraeg")
def hantel_schraeg():
    """Schräg zur Drehachse befestigte Hantel: L steht senkrecht zur Stange."""
    s = Skizze("hantel-schraeg")
    O = P(0, 0)
    th = np.radians(35)                   # Winkel Stange - Drehachse
    l = 1.9
    e = P(np.sin(th), np.cos(th))         # Richtung zu m1
    n = P(-np.cos(th), np.sin(th))        # senkrecht zur Stange (oben links)
    # Drehachse
    s.linie([P(0, -2.6), P(0, 2.2)], farbe=HILF, lw=0.8, strich=(0, (6, 3)))
    s.pfeil(P(0, 2.45), P(0, 3.4), farbe=DREH, label=r"$\vec\omega$",
            wo="ende", z=7)
    # Lager
    for y in (-2.6, 2.2):
        s.flaeche([P(-0.22, y - 0.12), P(0.22, y - 0.12), P(0.22, y + 0.12),
                   P(-0.22, y + 0.12)], farbe=KOERPER_DUNKEL, z=2)
    # Stange und Massen
    m1, m2 = O + l * e, O - l * e
    s.linie([m2, m1], farbe=KONTUR, lw=2.0, z=3)
    kugel(s, m1, 0.26, farbe=ORT, z=4)
    kugel(s, m2, 0.26, farbe=ORT, z=4)
    s.text(m1 + P(0.32, 0.05), r"$m_1$", anker="e")
    s.text(m2 + P(-0.32, -0.05), r"$m_2$", anker="w")
    # Bahnkreise der Massen (Ellipsen in Schrägsicht)
    for m in (m1, m2):
        s.linie(geo.ellipse(P(0, m[1]), abs(m[0]), 0.22), farbe=BAHN,
                lw=0.6, strich=(0, (3, 2)), z=1)
    # Drehimpuls senkrecht zur Stange
    s.pfeil(O, O + 1.7 * n, farbe=DREH, label=r"$\vec L$", wo="ende", z=7)
    s.punkt(O, z=8)
    s.text(O + P(0.12, -0.12), r"$O$", anker="se")
    s.winkelbogen(O, 90, 55, 0.7, label=r"$\vartheta$")
    return s
