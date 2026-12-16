"""Abbildungen Kapitel 3 (Dynamik)."""
import numpy as np

from abb import Graph, Skizze, abbildung, geo
from abb.koerper import klotz, kugel
from abb.stil import (BESCHL, DREH, GESCHW, HILF, KONTUR, KOERPER,  # noqa
                      KOERPER_DUNKEL, KOERPER_HELL, KRAFT, LW_ACHSE, LW_BAHN,
                      LW_KURVE, ORT, TEXT, WASSER, mische)

P = geo.P
BAHN = mische(TEXT, (1, 1, 1), 0.2)
KRAFT_HELL = mische(KRAFT, (1, 1, 1), 0.4)


def achsenkreuz(s, o, labels, farbe=TEXT, L=1.3):
    """Flaches Schrägbild-Achsenkreuz: y rechts, z oben, x schräg vorne."""
    o = np.asarray(o, float)
    for d, lab in ((P(L, 0), labels[1]), (P(0, L), labels[2]),
                   (P(-0.62, -0.52) * L / 1.3, labels[0])):
        s.pfeil(o, o + d, farbe=farbe, lw=LW_ACHSE, klein=True,
                label=f"${lab}$", z=4)


@abbildung("trafo")
def trafo():
    s = Skizze("trafo")
    O, O2 = P(0, 0), P(4.8, 1.4)
    Pp = P(3.3, -1.6)
    achsenkreuz(s, O, ("x", "y", "z"))
    achsenkreuz(s, O2, ("x'", "y'", "z'"), farbe=mische(TEXT, (1, 1, 1), .35))
    s.text(O + P(-0.08, 0.08), r"$O$", anker="nw")
    s.text(O2 + P(-0.08, 0.08), r"$O'$", anker="nw")
    s.text(O + P(0.75, 0.75), r"$\IS$", anker="c")
    s.text(O2 + P(0.75, 0.75), r"$\BS$", anker="c")
    s.pfeil(O, O2, farbe=HILF, label=r"$\vec R(t)$", wo="mitte", z=5)
    s.pfeil(O, Pp, farbe=ORT, label=r"$\vec r(t)$", wo="mitte-r", z=5)
    s.pfeil(O2, Pp, farbe=mische(ORT, (1, 1, 1), 0.35),
            label=r"$\vec r\,'(t)$", wo="mitte-r", z=5)
    s.punkt(Pp)
    s.text(Pp + P(0, -0.12), r"$P$", anker="s")
    V0 = O2 + P(0.55, -0.75)
    s.pfeil(V0, V0 + P(0.9, 0), farbe=GESCHW, label=r"$\vec V$", z=5)
    return s


@abbildung("kiste")
def kiste():
    s = Skizze("kiste")
    ecken, M, t, n = klotz(s, P(0, 0), 1.6, 1.0)
    L1, L2 = ecken[3], ecken[2]
    F1, F2, FG = 1.9 * geo.richtung(115), 1.9 * geo.richtung(65), P(0, -1.5)
    s.pfeil(L1, L1 + F1, farbe=KRAFT, label=r"$\vec F_1$", z=7)
    s.pfeil(L2, L2 + F2, farbe=KRAFT, label=r"$\vec F_2$", z=7)
    s.pfeil(M, M + FG, farbe=KRAFT, label=r"$\vec F_G$", z=7)
    s.punkt(M, z=8)
    # Vektoraddition (Phase 1), gleicher Massstab
    O = P(4.4, -0.7)
    A, B = O + F1, O + F1 + F2
    C = B + FG
    s.pfeil(O, A, farbe=KRAFT_HELL, label=r"$\vec F_1$", wo="mitte", z=6)
    s.pfeil(A, B, farbe=KRAFT_HELL, label=r"$\vec F_2$", wo="mitte", z=6)
    s.pfeil(B, C, farbe=KRAFT_HELL, label=r"$\vec F_G$", wo="mitte", z=6)
    s.pfeil(O, C, farbe=KRAFT, lw=1.5, label=r"$\vec F_\tx{res}$",
            wo="mitte-r", z=7)
    s.punkt(O, z=8)
    return s


@abbildung("statik")
def statik():
    s = Skizze("statik")
    # (a) Boot in Aufsicht
    s.flaeche([P(-2.3, -1.5), P(3.1, -1.5), P(3.1, 1.6), P(-2.3, 1.6)],
              farbe=WASSER, kontur=None, z=0.5)
    oben = geo.bezier(P(-1.6, 0), P(-1.2, 0.75), P(1.2, 0.75), P(1.9, 0), 80)
    unten = geo.bezier(P(1.9, 0), P(1.2, -0.75), P(-1.2, -0.75), P(-1.6, 0),
                       80)
    s.verlauf(np.vstack([oben, unten[1:]]), c1=mische(KOERPER, (1, 1, 1), .3),
              c2=KOERPER_DUNKEL, richtung=(0.3, -1), z=2)
    P1, P2 = P(-1.0, 0.33), P(1.1, -0.33)
    s.pfeil(P1, P1 + P(0, 1.05), farbe=KRAFT, label=r"$\vec F_1$", wo="mitte",
            z=7)
    s.pfeil(P2, P2 + P(0, -1.05), farbe=KRAFT,
            label=r"$\vec F_2 = -\vec F_1$", wo="mitte", z=7)
    s.punkt(P1)
    s.punkt(P2)
    s.drehpfeil(P(0.05, 0.0), 0.9, 150, 40, farbe=DREH, z=6) if False else None
    s.drehpfeil(P(0.05, 0.05), 0.95, 140, 50, farbe=DREH, z=6)
    s.text(P(0.4, -2.0), r"(a) Boot (Aufsicht): nicht statisch", anker="s")
    # (b) Bücherregal
    x0 = 5.9
    for x in (x0 - 1.6, x0 + 1.6):
        s.flaeche([P(x - 0.06, -1.0), P(x + 0.06, -1.0), P(x + 0.06, 2.0),
                   P(x - 0.06, 2.0)], farbe=KOERPER_DUNKEL, z=2)
    xs = np.linspace(-1.54, 1.54, 60)
    bieg = -0.13 * (1 - (xs / 1.54) ** 2)
    brett_o = np.column_stack([x0 + xs, 0.06 + bieg])
    brett_u = np.column_stack([x0 + xs[::-1], -0.1 + bieg[::-1]])
    s.verlauf(np.vstack([brett_o, brett_u]), c1=KOERPER, c2=KOERPER_DUNKEL,
              richtung=(0, -1), z=3)
    farben = [ORT, GESCHW, BESCHL, DREH, ORT, KRAFT]
    hs = [0.85, 1.0, 0.8, 0.95, 0.9, 0.75]
    for i, (h, f) in enumerate(zip(hs, farben)):
        xl = x0 - 1.2 + 0.31 * i
        yb = 0.06 - 0.13 * (1 - ((xl + 0.14 - x0) / 1.54) ** 2)
        s.verlauf([P(xl, yb), P(xl + 0.27, yb), P(xl + 0.27, yb + h),
                   P(xl, yb + h)], c1=mische(f, (1, 1, 1), 0.7),
                  c2=mische(f, (1, 1, 1), 0.45), richtung=(1, 0), z=4, lw=0.6)
    SB = P(x0 - 0.5, 0.45)
    s.pfeil(SB, SB + P(0, -1.3), farbe=KRAFT, label=r"$\vec F_G$",
            wo="ende", z=7)
    s.punkt(SB, z=8)
    # Brett trägt die Bücher: gleiche Wirkungslinie wie F_G
    FB = P(SB[0], 0.06 - 0.13 * (1 - ((SB[0] - x0) / 1.54) ** 2))
    s.pfeil(FB, FB + P(0, 1.3), farbe=KRAFT, label=r"$\vec F_\tx{Brett}$",
            z=7)
    s.punkt(FB, z=8)
    s.text(P(x0, -2.0), r"(b) Bücherregal: statisch", anker="s")
    return s


@abbildung("feder")
def feder():
    s = Skizze("feder")
    s.boden(P(0, -0.0), P(0, 1.6), seite=1)
    s.boden(P(0, 0), P(7.0, 0))
    x0, x = 3.4, 4.6
    s.hilfslinie([P(x0, -0.3), P(x0, 1.9)])
    s.text(P(x0, 1.95), r"$x=0$", anker="n")
    s.feder(P(0, 0.42), P(x, 0.42), windungen=10, breite=0.32)
    ecken, M, _, _ = klotz(s, P(x + 0.5, 0), 1.0, 0.95)
    s.text(M, r"$m$", anker="c")
    s.hilfslinie([P(x, 1.0), P(x, 1.9)])
    s.mass(P(x0, 1.55), P(x, 1.55), r"$x$", versatz=0, abstand=0.06)
    A = P(x, 0.75)
    bf = s.pfeil(A, A + P(-0.9, 0), farbe=KRAFT, z=7)
    s.text(A + P(-0.08, 0.1), r"$\vec F_\tx{Feder}$", anker="nw",
           farbe=KRAFT, besitzer=bf)
    s.pfeil(P(5.9, -0.55), P(6.9, -0.55), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$x$")
    return s


@abbildung("normalkraft")
def normalkraft():
    s = Skizze("normalkraft")
    for dx, w, lab in ((0, 0, "(a)"), (4.8, 20, "(b)")):
        o = P(dx, 0)
        t = geo.richtung(w)
        n = P(-t[1], t[0])
        s.boden(o - 1.6 * t, o + 1.6 * t)
        klotz(s, o, 1.2, 0.8, winkel=w)
        # beide greifen in der Mitte der Kontaktfläche an, auf derselben
        # Wirkungslinie senkrecht zur Unterlage
        s.pfeil(o, o + 1.25 * n, farbe=KRAFT, label=r"$\vec F_N$", z=7)
        s.pfeil(o, o - 1.1 * n, farbe=KRAFT_HELL, label=r"$\vec F_A$", z=7)
        s.punkt(o, z=8)
        s.text(o + P(-1.8, 1.9), lab, anker="e")
    return s


@abbildung("zentripetalkraft")
def zentripetalkraft():
    s = Skizze("zentripetalkraft")
    O, R, phi = P(0, 0), 1.9, 50
    s.linie(geo.kreis(O, R), farbe=BAHN, lw=LW_BAHN, z=2)
    Pp = R * geo.richtung(phi)
    s.hilfslinie([O, P(R, 0)])
    s.hilfslinie([O, Pp])
    s.text(0.38 * Pp + 0.1 * geo.richtung(phi + 90), r"$R$", anker="nw")
    s.winkelbogen(O, 0, phi, r=0.5, label=r"$\varphi$")
    s.pfeil(Pp, 0.42 * Pp, farbe=KRAFT, label=r"$\vec F_\tx{ZP}$",
            wo="mitte", z=7)
    s.pfeil(Pp, Pp + 1.3 * geo.richtung(phi + 90), farbe=GESCHW,
            label=r"$\vec v$", z=7)
    kugel(s, Pp, 0.18, z=6)
    s.text(Pp + P(0.24, 0), r"$m$", anker="e")
    s.punkt(O)
    s.text(O + P(0, -0.1), r"$O$", anker="s")
    return s


@abbildung("komet")
def komet():
    s = Skizze("komet")
    a, b = 3.0, 1.5
    c = np.sqrt(a * a - b * b)
    s.linie(geo.ellipse(P(0, 0), a, b), farbe=BAHN, lw=LW_BAHN, z=2)
    S = P(c, 0)
    kugel(s, S, 0.28, farbe=BESCHL, z=4)
    s.text(S + P(-0.2, -0.3), r"Sonne", anker="sw")
    tt = np.radians(200)
    K = P(a * np.cos(tt), b * np.sin(tt))
    v = geo.einheit(P(-a * np.sin(tt), b * np.cos(tt)))
    s.hilfslinie([K, S])
    s.pfeil(K, K + 1.3 * geo.einheit(S - K), farbe=KRAFT,
            label=r"$\vec F_\tx{ZP}$", wo="mitte", z=7)
    s.pfeil(K, K + 1.2 * v, farbe=GESCHW, label=r"$\vec v$", z=7)
    kugel(s, K, 0.09, farbe=ORT, z=6)
    s.text(K + P(-0.3, -0.2), r"Komet", anker="sw")
    return s


@abbildung("reibung")
def reibung():
    s = Skizze("reibung")
    g = Graph(s, 0, 1.0, 1.0)
    g.achsen(0, 6.3, 0, 3.1, r"$t$", r"$F_\tx{R}/F_N$")
    s.flaeche([g(0, 0), g(3.6, 2.4), g(3.6, 0)],
              farbe=mische(KRAFT, (1, 1, 1), 0.9), kontur=None, z=1)
    g.kurve([0, 3.6, 3.6, 5.9], [0, 2.4, 1.5, 1.5], farbe=KRAFT, lw=LW_KURVE,
            z=4)
    for y, lab in ((2.4, r"$\mu_\tx{H}$"), (1.5, r"$\mu_\tx{G}$")):
        s.hilfslinie([g(0, y), g(3.6, y)])
        s.text(g(0, y) + P(-0.1, 0), lab, anker="w")
    s.text(g(2.5, 0.75), r"haftet", anker="c")
    s.text(g(4.75, 1.62), r"gleitet", anker="n")
    return s


@abbildung("kiste-schieben")
def kiste_schieben():
    s = Skizze("kiste-schieben")
    daten = [(0.45, 0.45, "haftet"), (0.8, 0.8, "haftet"),
             (1.1, 1.1, "haftet gerade noch"), (1.1, 0.75, "gleitet")]
    for i, (F, H, lab) in enumerate(daten):
        o = P(i * 3.6, 0)
        s.boden(o + P(-1.2, 0), o + P(1.95, 0))
        ecken, M, _, _ = klotz(s, o + P(0.65, 0), 1.3, 0.9)
        bf = s.pfeil(o + P(-F, 0.6), o + P(0, 0.6), farbe=KRAFT, z=7)
        s.text(o + P(-0.06, 0.7), f"$\\vec F_{i + 1}$", anker="nw",
               farbe=KRAFT, besitzer=bf)
        bes = s.pfeil(o + P(0.65 + H / 2, 0.1), o + P(0.65 - H / 2, 0.1),
                      farbe=KRAFT, z=7)
        s.text(o + P(0.65, 0.25), r"$\vec F_\tx{R}$", anker="n",
               farbe=KRAFT, besitzer=bes)
        s.text(o + P(0.4, -0.3), lab, anker="s")
    V = P(3 * 3.6 + 0.3, 1.2)
    s.pfeil(V, V + P(0.7, 0), farbe=GESCHW, label=r"$\vec v$")
    return s


OEL = mische(BESCHL, (1, 1, 1), 0.82)
HAUT = mische(BESCHL, (1, 1, 1), 0.7)


def becken(s, x0, x1, h, pegel, fluid=WASSER, z=1):
    """Offenes Gefäss (Seitenansicht) mit Fluid bis zur Höhe ``pegel``."""
    s.flaeche([P(x0, 0), P(x1, 0), P(x1, pegel), P(x0, pegel)], farbe=fluid,
              kontur=None, z=z)
    s.linie([P(x0, pegel), P(x1, pegel)], farbe=mische(ORT, (1, 1, 1), 0.3),
            lw=0.6, z=z + 0.2)
    s.linie([P(x0, h), P(x0, 0), P(x1, 0), P(x1, h)], farbe=KONTUR, lw=1.1,
            z=z + 2)


@abbildung("pfefferkorn")
def pfefferkorn():
    s = Skizze("pfefferkorn")
    becken(s, 0, 4.2, 4.0, 3.6, fluid=OEL)
    tau = np.linspace(0, 2.6, 200)
    bahn = np.column_stack([0.35 + 1.5 * (1 - np.exp(-tau)),
                            3.6 - (0.95 * tau - 0.5 * (1 - np.exp(-tau)))])
    s.hilfslinie(bahn)
    s.text(P(4.05, 0.15), r"Öl, $\eta$", anker="nw")
    va = geo.einheit(P(1.5, -0.45))
    s.pfeil(bahn[0], bahn[0] + 0.95 * va, farbe=GESCHW, label=r"$\vec v_a$",
            z=7)
    K = bahn[-1]
    s.pfeil(K, K + P(0, -1.05), farbe=KRAFT, label=r"$\vec F_G$", wo="mitte",
            z=7)
    # alle Kräfte greifen im Kugelmittelpunkt an (eine Wirkungslinie);
    # F_A und F_Reib aneinandergehängt, zusammen so lang wie F_G
    s.pfeil(K, K + P(0, 0.65), farbe=KRAFT_HELL,
            label=r"$\vec F_A$", wo="mitte-r", abstand=0.14, z=7)
    s.pfeil(K + P(0, 0.65), K + P(0, 1.05), farbe=KRAFT_HELL,
            label=r"$\vec F_\tx{Reib}$", wo="mitte-r", abstand=0.14,
            z=7)
    kugel(s, K, 0.11, farbe=mische(TEXT, (1, 1, 1), 0.3), z=8)
    V = K + P(1.7, 0.3)
    s.pfeil(V, V + P(0, -0.6), farbe=GESCHW, label=r"$\vec v$", wo="mitte",
            abstand=0.18, z=7)
    o = P(-1.4, 2.8)
    s.pfeil(o, o + P(0.7, 0), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$x$")
    s.pfeil(o, o + P(0, 0.7), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$y$")
    return s


@abbildung("actio-reactio")
def actio_reactio():
    s = Skizze("actio-reactio")
    A, B = P(0, 0), P(3.6, 0)
    for M, n in ((A, "1"), (B, "2")):
        kugel(s, M, 0.55)
        s.text(M, f"${n}$", anker="c")
    s.pfeil(P(0.55, 0), P(1.6, 0), farbe=KRAFT, label=r"$\vec F_{2\to1}$",
            wo="mitte", z=7)
    s.pfeil(P(3.05, 0), P(2.0, 0), farbe=KRAFT, label=r"$\vec F_{1\to2}$",
            wo="mitte-r", z=7)
    s.text(P(1.8, -1.75), r"(a) Kraft und Gegenkraft", anker="s")
    o = P(7.0, -0.2)
    s.boden(o + P(-1.4, 0), o + P(1.4, 0))
    _, M, _, _ = klotz(s, o, 1.2, 0.8)
    # F_G greift im Schwerpunkt an, F_N in der Mitte der Auflagefläche;
    # beide auf derselben Wirkungslinie
    s.pfeil(M, M + P(0, -1.0), farbe=KRAFT, label=r"$\vec F_G$", wo="ende",
            z=7)
    s.punkt(M, z=8)
    s.pfeil(o, o + P(0, 1.0), farbe=KRAFT, label=r"$\vec F_N$", z=7)
    s.punkt(o, z=8)
    s.text(P(7.0, -1.75), r"(b) Kräftegleichgewicht", anker="s")
    return s


@abbildung("taste")
def taste():
    s = Skizze("taste")
    # Taste (Höhe 0.9) auf einer Feder; alle Kräfte auf der Mittellinie
    s.verlauf([P(-1.0, -2.05), P(1.0, -2.05), P(1.0, -1.85), P(-1.0, -1.85)],
              c1=KOERPER, c2=KOERPER_DUNKEL, richtung=(0, -1), z=3)
    s.feder(P(0, -1.85), P(0, -0.8), windungen=6, breite=0.4)
    s.verlauf([P(-0.8, -0.8), P(0.8, -0.8), P(0.8, 0.1), P(-0.8, 0.1)],
              c1=mische(KOERPER, (1, 1, 1), 0.3), c2=KOERPER_DUNKEL,
              richtung=(0.3, -1), z=3)
    s.text(P(-0.85, 0.3), r"Taste", anker="w")
    finger = [P(-0.3, 0.1), P(0.3, 0.1), P(0.3, 2.0), P(-0.3, 2.0)]
    t = np.linspace(0, np.pi, 30)
    kuppe = np.column_stack([0.3 * np.cos(t + np.pi), 0.4 - 0.3 * np.sin(t)])
    finger = np.vstack([kuppe[::-1][::-1], [P(0.3, 2.0), P(-0.3, 2.0)]])
    s.verlauf(finger, c1=HAUT, c2=mische(BESCHL, (1, 1, 1), 0.45),
              richtung=(1, 0), z=4)
    s.text(P(-0.4, 1.75), r"Finger", anker="w")
    F = 0.55
    C, D = P(0, 0.1), P(0, -0.8)   # Kontakt Finger/Taste und Taste/Feder
    # Kraftpaar am Kontakt Finger/Taste: beide greifen in C an
    b1 = s.pfeil(C, C + P(0, F), farbe=KRAFT_HELL, z=7)
    s.text(P(0.42, 0.45), r"$\vec F_{\tx{Taste}\to\tx{Finger}}$", anker="e",
           farbe=KRAFT_HELL, besitzer=b1)
    b2 = s.pfeil(C, C - P(0, F), farbe=KRAFT, z=7)
    s.text(P(0.9, -0.2), r"$\vec F_{\tx{Finger}\to\tx{Taste}}$", anker="e",
           farbe=KRAFT, besitzer=b2)
    # Federkraft greift in D an (Pfeilspitze am Angriffspunkt)
    b3 = s.pfeil(D - P(0, F), D, farbe=KRAFT, z=7)
    s.text(P(0.45, -1.1), r"$\vec F_{\tx{Feder}\to\tx{Taste}}$", anker="e",
           farbe=KRAFT, besitzer=b3)
    for q in (C, D):
        s.punkt(q, z=8)
    return s


@abbildung("tasse")
def tasse():
    s = Skizze("tasse")
    s.boden(P(-3.0, 0), P(3.2, 0))
    s.verlauf([P(0, 0), P(1.7, 0), P(1.58, 1.3), P(0.12, 1.3)],
              c1=mische(KOERPER, (1, 1, 1), 0.4), c2=KOERPER_DUNKEL,
              richtung=(1, -0.3), z=3)
    s.linie(geo.kreis(P(1.64, 0.7), 0.35, 90, -90, 40), farbe=KONTUR, lw=2.2,
            z=2.5)
    finger = np.vstack([[P(-2.6, 0.45), P(-0.22, 0.45)],
                        geo.kreis(P(-0.22, 0.7), 0.25, -90, 90, 30),
                        [P(-2.6, 0.95)]])
    s.verlauf(finger, c1=HAUT, c2=mische(BESCHL, (1, 1, 1), 0.45),
              richtung=(0, -1), z=4)
    s.pfeil(P(0.2, 0.7), P(1.3, 0.7), farbe=KRAFT, z=7)
    bes = object()
    s.hilfslinie([P(0.85, 0.78), P(1.05, 1.6)], besitzer=bes)
    s.text(P(1.05, 1.65), r"$\vec F_{\tx{Finger}\to\tx{Tasse}}$", anker="n",
           farbe=KRAFT, besitzer=bes)
    b2 = s.pfeil(P(-0.15, 0.7), P(-1.25, 0.7), farbe=KRAFT_HELL, z=7)
    s.text(P(-2.55, 1.05), r"$\vec F_{\tx{Tasse}\to\tx{Finger}}$",
           anker="ne", farbe=KRAFT_HELL, besitzer=b2)
    s.pfeil(P(1.45, 0.12), P(0.45, 0.12), farbe=KRAFT, z=7)
    b3 = object()
    s.hilfslinie([P(1.5, 0.14), P(2.08, 0.3)], besitzer=b3)
    s.text(P(2.12, 0.3), r"$\vec F_\tx{Reib}$", anker="e", farbe=KRAFT,
           besitzer=b3)
    return s


@abbildung("auftrieb")
def auftrieb():
    s = Skizze("auftrieb")
    becken(s, 0, 4.4, 3.3, 2.8)
    _, M, _, _ = klotz(s, P(2.2, 1.0), 1.6, 1.0)
    s.text(P(3.12, 1.75), r"$\rho_\tx{K},\,V_\tx{K}$", anker="e")
    # vollständig eingetaucht, homogen: F_G und F_A greifen in M an
    s.pfeil(M, M + P(0, -0.82), farbe=KRAFT, label=r"$\vec F_G$", z=7)
    s.pfeil(M, M + P(0, 0.64), farbe=KRAFT, label=r"$\vec F_\tx{A}$", z=7)
    s.punkt(M, z=8)
    s.text(P(0.15, 0.3), r"$\rho_\tx{Fluid}$", anker="e", farbe=ORT)
    return s


def _schiffchen(s, y_unten, z=4):
    rumpf = [P(0.7, y_unten + 0.45), P(0.85, y_unten), P(1.55, y_unten),
             P(1.7, y_unten + 0.45)]
    s.verlauf(rumpf, c1=(1, 1, 1), c2=KOERPER, richtung=(0.3, -1), z=z)


@abbildung("wasserspiegel")
def wasserspiegel():
    s = Skizze("wasserspiegel")
    ku = mische(TEXT, (1, 1, 1), 0.25)
    # (a) Kugel im Schiffchen
    becken(s, 0, 2.4, 2.0, 1.35)
    _schiffchen(s, 1.15)
    kugel(s, P(1.2, 1.33), 0.15, farbe=ku, z=5)
    s.text(P(1.2, -0.15), r"(a)", anker="s")
    # (b) Kugel am Boden, Schiffchen leichter, Spiegel tiefer
    dx = 3.6
    s.ax.patches  # noqa: B018
    sb = s
    sb.flaeche([P(dx, 0), P(dx + 2.4, 0), P(dx + 2.4, 1.2), P(dx, 1.2)],
               farbe=WASSER, kontur=None, z=1)
    sb.linie([P(dx, 1.2), P(dx + 2.4, 1.2)], farbe=mische(ORT, (1, 1, 1), .3),
             lw=0.6, z=1.2)
    sb.linie([P(dx, 2.0), P(dx, 0), P(dx + 2.4, 0), P(dx + 2.4, 2.0)],
             farbe=KONTUR, lw=1.1, z=3)
    rumpf = [P(dx + 0.7, 1.55), P(dx + 0.85, 1.1), P(dx + 1.55, 1.1),
             P(dx + 1.7, 1.55)]
    s.verlauf(rumpf, c1=(1, 1, 1), c2=KOERPER, richtung=(0.3, -1), z=4)
    kugel(s, P(dx + 1.7, 0.15), 0.15, farbe=ku, z=5)
    s.hilfslinie([P(2.4, 1.35), P(dx + 2.6, 1.35)])
    s.text(P(dx + 1.2, -0.15), r"(b)", anker="s")
    return s


@abbildung("traegheitskraft")
def traegheitskraft():
    s = Skizze("traegheitskraft")
    s.boden(P(-0.8, -0.5), P(6.6, -0.5))
    aussen = [P(0, 0), P(4.6, 0), P(4.6, 3.6), P(0, 3.6)]
    s.verlauf(aussen, c1=KOERPER, c2=KOERPER_DUNKEL, richtung=(0.3, -1), z=1)
    s.flaeche([P(0.15, 0.15), P(4.45, 0.15), P(4.45, 3.45), P(0.15, 3.45)],
              farbe=(1, 1, 1), kontur=KONTUR, lw=0.5, z=1.6)
    for x in (0.9, 3.7):
        kugel(s, P(x, -0.25), 0.25, farbe=mische(TEXT, (1, 1, 1), 0.4), z=2)
    al = 25
    A = P(2.8, 3.45)
    B = A + 2.3 * geo.richtung(-90 - al)
    s.linie([A, B], farbe=KONTUR, lw=0.9, z=4)
    s.hilfslinie([A, A + P(0, -2.5)])
    s.winkelbogen(A, -90, -90 - al, r=0.75, label=r"$\alpha$")
    F = 0.8
    s.pfeil(B, B + P(0, -F), farbe=KRAFT, label=r"$\vec F_G$", wo="mitte",
            z=7)
    s.pfeil(B, B + P(-F * np.tan(np.radians(al)), 0), farbe=KRAFT,
            label=r"$\vec F_\tx{T}$", z=7)
    s.pfeil(B, B + F / np.cos(np.radians(al)) * geo.einheit(A - B),
            farbe=KRAFT, label=r"$\vec F_\tx{Seil}$", wo="mitte", z=7)
    kugel(s, B, 0.1, farbe=mische(TEXT, (1, 1, 1), 0.3), z=8)
    s.pfeil(P(5.0, 1.8), P(6.1, 1.8), farbe=BESCHL, label=r"$\vec A_0$",
            wo="mitte", z=7)
    return s


@abbildung("flugzeug")
def flugzeug():
    s = Skizze("flugzeug")
    k = 1.2
    nase = geo.bezier(P(6.2, 0), P(7.2, 0), P(7.6, 0.5), P(7.6, 0.85), 40)
    nase2 = geo.bezier(P(7.6, 0.85), P(7.6, 1.4), P(7.0, 1.7), P(6.2, 1.7),
                       40)
    rumpf = np.vstack([[P(0, 0)], nase, nase2[1:],
                       [P(0.6, 1.7), P(-0.2, 2.6), P(-0.7, 2.6),
                        P(-0.3, 0.9)]]) * k
    s.verlauf(rumpf, c1=mische(KOERPER, (1, 1, 1), 0.55), c2=KOERPER,
              richtung=(0, -1), z=1)
    for x in np.arange(0.9, 6.0, 0.75):
        if 2.3 < x < 5.0:
            continue
        s.flaeche(geo.ellipse(P(x, 1.2) * k, 0.12, 0.17, n=40),
                  farbe=mische(ORT, (1, 1, 1), 0.7), kontur=KONTUR, lw=0.4,
                  z=1.5)
    sitz = mische(TEXT, (1, 1, 1), 0.35)
    for a, b in ((P(3.4, 0.05), P(3.4, 0.35)), (P(2.95, 0.35), P(3.85, 0.35)),
                 (P(2.95, 0.35), P(2.95, 1.3))):
        s.linie([a * k, b * k], farbe=sitz, lw=2.6, z=3)
    from abb.figur import POSE_SITZEN, becken_fuer, figur, pose
    ps = pose(POSE_SITZEN, rumpf=95, oberarm_v=-75, unterarm_v=-5,
              oberarm_h=-80, unterarm_h=-8)
    Hf = 1.5 * k
    rb = 0.04 * Hf
    g = figur(s, P(2.95 * k + 0.09 * Hf, 0.35 * k + rb + 0.012), ps, H=Hf,
              z=4)
    S = g["S"]
    F = 1.1 * k
    s.pfeil(S, S + P(-F, 0), farbe=KRAFT,
            label=r"$\vec F_\tx{T} = -m\vec A_0$", z=7)
    L0 = P(2.95 * k, g["schulter"][1] - 0.12 * Hf)
    s.pfeil(L0, L0 + P(F, 0), farbe=KRAFT_HELL,
            label=r"$\vec F_\tx{Sitz}$", z=7)
    s.punkt(S, z=8)
    o = P(5.9, 0.3) * k
    s.pfeil(o, o + P(0.7, 0), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$x'$")
    s.pfeil(o, o + P(0, 0.7), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$y'$")
    a = P(2.6, -0.5) * k
    s.pfeil(a, a + P(1.8 * k, 0), farbe=BESCHL, label=r"$\vec A_0$", z=7)
    return s


ERDE = mische(ORT, (1, 1, 1), 0.35)


def person(s, mitte, drehung=0.0, m=1.0, z=5):
    """Schwebende Piktogramm-Figur, Schwerpunkt bei ``mitte``."""
    from abb.figur import becken_fuer, figur, gedreht
    p = gedreht(POSE_SCHWEBEN, drehung)
    return figur(s, becken_fuer(p, m, S=mitte), p, H=m, z=z)


POSE_SCHWEBEN = dict(rumpf=90, oberarm_v=-20, unterarm_v=25, oberarm_h=-150,
                     unterarm_h=-110, oberschenkel_v=-70, unterschenkel_v=-110,
                     oberschenkel_h=-105, unterschenkel_h=-85)


@abbildung("schwerelos")
def schwerelos():
    s = Skizze("schwerelos")
    x = np.linspace(-2.4, 2.4, 120)
    s.hilfslinie(np.column_stack([x, 1.7 - 0.45 * x * x]))
    kapsel = np.vstack([geo.kreis(P(0.55, 2.35), 0.2, 0, 90, 10),
                        geo.kreis(P(-0.55, 2.35), 0.2, 90, 180, 10),
                        geo.kreis(P(-0.55, 1.05), 0.2, 180, 270, 10),
                        geo.kreis(P(0.55, 1.05), 0.2, 270, 360, 10)])
    s.verlauf(kapsel, c1=mische(KOERPER, (1, 1, 1), 0.6), c2=KOERPER,
              richtung=(0.3, -1), z=2)
    person(s, P(-0.05, 1.7), drehung=20, m=1.15, z=4)
    s.pfeil(P(1.3, 2.4), P(1.3, 1.5), farbe=BESCHL, label=r"$\vec a = \vec g$",
            wo="mitte", z=7)
    s.pfeil(P(-0.48, 1.5), P(-0.48, 1.08), farbe=BESCHL, klein=True,
            label=r"$\vec g$", wo="mitte", z=7)
    s.text(P(0.2, -1.2), r"(a) Kapsel im freien Fall", anker="s")
    o = P(6.4, 0.8)
    kugel(s, o, 0.95, farbe=ERDE, z=2)
    s.text(o, r"Erde", anker="c", farbe=(1, 1, 1))
    s.hilfslinie(geo.kreis(o, 1.85))
    Q = o + 1.85 * geo.richtung(50)
    _, _, _, _ = klotz(s, Q - 0.12 * geo.richtung(140), 0.36, 0.24,
                       winkel=-40, z=4)
    s.pfeil(Q, Q + 0.8 * geo.einheit(o - Q), farbe=KRAFT,
            label=r"$\vec F_G = \vec F_\tx{ZP}$", wo="mitte", z=7)
    s.pfeil(Q, Q + 0.95 * geo.richtung(140), farbe=GESCHW, label=r"$\vec v$",
            z=7)
    s.text(o + P(0, -2.0), r"(b) Raumstation", anker="s")
    return s


@abbildung("parabelflug")
def parabelflug():
    s = Skizze("parabelflug")
    g = Graph(s, 0, 1.0, 1.0)
    g.achsen(0, 7.4, 0, 3.2, r"$x$", r"$y$")
    grau = mische(TEXT, (1, 1, 1), 0.55)
    an = np.vstack([[P(0.2, 0.8)], geo.bezier(P(1.2, 0.8), P(1.75, 0.8),
                                               P(1.93, 1.5), P(2.2, 1.816),
                                               40)])
    ab = np.vstack([geo.bezier(P(5.0, 1.816), P(5.27, 1.5), P(5.45, 0.8),
                               P(6.0, 0.8), 40), [P(7.0, 0.8)]])
    s.linie(an, farbe=grau, lw=LW_BAHN, z=3)
    s.linie(ab, farbe=grau, lw=LW_BAHN, z=3)
    x = np.linspace(2.2, 5.0, 100)
    s.linie(np.column_stack([x, 2.6 - 0.4 * (x - 3.6) ** 2]), farbe=ORT,
            lw=2.0, z=4)
    for xx in (2.2, 5.0):
        s.hilfslinie([P(xx, 1.816), P(xx, 0)])
    s.text(P(3.6, 2.75), r"freier Fall, $\vec a = \vec g$", anker="n",
           farbe=ORT)
    s.mass(P(2.2, 0.2), P(5.0, 0.2), r"Schwerelosigkeit", versatz=0,
           abstand=0.06)
    s.pfeil(P(6.3, 2.6), P(6.3, 1.7), farbe=BESCHL, label=r"$\vec g$",
            wo="mitte", z=7)
    return s


def _scheibe(s, o, R):
    s.verlauf(geo.kreis(o, R), c1=mische(KOERPER, (1, 1, 1), 0.65),
              c2=mische(KOERPER, (1, 1, 1), 0.2), richtung=(0.3, -1), z=1,
              kontur=KONTUR, lw=1.3)


@abbildung("raumstation")
def raumstation():
    s = Skizze("raumstation")
    R, r = 1.8, 0.9
    for o, lab in ((P(0, 0), "(a) im Inertialsystem"),
                   (P(5.0, 0), "(b) im rotierenden System")):
        _scheibe(s, o, R)
        s.hilfslinie([o, o + P(0, -r)])
        s.text(o + P(0, -2.1), lab, anker="s")
    O = P(0, 0)
    s.drehpfeil(O, 0.5, 60, 300, farbe=DREH, z=5)
    s.text(P(0, 0.62), r"$\vec\omega$", anker="n", farbe=DREH)
    s.linie([P(0, -r), P(np.sqrt(R * R - r * r), -r)], farbe=ORT,
            strich=(0, (4, 2)), lw=1.1, z=4)
    s.pfeil(P(0, -r), P(0.9, -r), farbe=GESCHW, label=r"$\vec v_0$",
            wo="mitte-r", z=7)
    s.punkt(P(0, -r), z=8)
    o = P(5.0, 0)
    t = np.linspace(0, np.sqrt(3), 80)
    bahn = np.column_stack([r * t * np.cos(t) - r * np.sin(t),
                            -r * t * np.sin(t) - r * np.cos(t)]) + o
    s.linie(bahn, farbe=ORT, strich=(0, (4, 2)), lw=1.1, z=4)
    s.pfeil(o + P(0, -r), o + P(0, -r - 0.55), farbe=KRAFT,
            label=r"$\vec F_\tx{ZF}$", wo="mitte", z=7)
    s.punkt(o + P(0, -r), z=8)
    return s


@abbildung("drehebene")
def drehebene():
    s = Skizze("drehebene")
    O, R = P(0, 0), 3.0
    _scheibe(s, O, R)
    s.drehpfeil(O, 0.38, 225, 505, farbe=DREH, z=5)
    s.text(P(0.1, 0.5), r"$\vec\omega$", anker="n", farbe=DREH)
    Pp = 1.2 * geo.richtung(200)
    s.pfeil(O, Pp, farbe=mische(ORT, (1, 1, 1), 0.3), label=r"$\vec r\,'$",
            wo="mitte-r", abstand=0.15, z=5)
    s.linie(geo.bezier(Pp, Pp + 0.7 * geo.richtung(250),
                       Pp + 1.05 * geo.richtung(232),
                       Pp + 1.35 * geo.richtung(218), 40),
            farbe=GESCHW, strich=(0, (3, 2)), lw=0.8, z=4)
    s.pfeil(Pp, Pp + 1.0 * geo.richtung(250), farbe=GESCHW,
            label=r"$\vec v\,'$", wo="mitte", abstand=0.32, z=7)
    s.pfeil(Pp, Pp + 0.85 * geo.richtung(200), farbe=KRAFT,
            label=r"$\vec F_\tx{ZF}$", z=7)
    s.pfeil(Pp, Pp + 0.75 * geo.richtung(160), farbe=KRAFT,
            label=r"$\vec F_\tx{Cor}$", z=7)
    s.punkt(Pp, z=8)
    return s


@abbildung("federkarussell")
def federkarussell():
    s = Skizze("federkarussell")
    al, L = 40, 2.8
    s.linie([P(0, -0.4), P(0, 3.4)], farbe=KONTUR, lw=1.3, z=3)
    s.drehpfeil(P(0, -0.15), 0.35, 200, 520, ry=0.12, farbe=DREH, z=5)
    s.text(P(0.45, -0.15), r"$\omega$", anker="e", farbe=DREH)
    A = P(0, 3.2)
    B = A + L * geo.richtung(-90 + al)
    s.feder(A, B, windungen=9, breite=0.22)
    s.punkt(A, z=8)
    s.text(A + P(-0.1, 0.1), r"$A$", anker="nw")
    s.winkelbogen(A, -90, -90 + al, r=1.15, label=r"$\alpha$", label_r=0.8)
    s.text(A + 0.45 * (B - A) + 0.22 * geo.richtung(al), r"$l_2$",
           anker="ne")
    kugel(s, B, 0.14, farbe=mische(TEXT, (1, 1, 1), 0.35), z=6)
    s.text(B + P(0.2, 0), r"$m$", anker="e")
    s.hilfslinie([A, A + P(0, -L * np.cos(np.radians(al)) - 0.9)])
    s.hilfslinie([B, B + P(0, -0.9)])
    yR = B[1] - 0.7
    s.mass(P(0, yR), P(B[0], yR), r"$R$", versatz=0, abstand=0.1,
           anker="n")
    # Kräfte an der Masse
    o = P(5.8, 1.6)
    FG = 1.2
    Ff = FG / np.cos(np.radians(al)) * geo.richtung(90 + al)
    Fzp = P(-FG * np.tan(np.radians(al)), 0)
    s.hilfslinie([o, o + P(0, 1.3)])
    s.hilfslinie([o + Ff, o + Fzp])
    s.pfeil(o, o + P(0, -FG), farbe=KRAFT, label=r"$\vec F_G$", z=7)
    s.pfeil(o, o + Ff, farbe=KRAFT, label=r"$\vec F_\tx{Feder}$", z=7)
    # Dreieckskonstruktion: F_Feder an die Spitze von F_G verschoben
    s.pfeil(o + P(0, -FG), o + Fzp, farbe=KRAFT_HELL, lw=0.9, z=6)
    s.pfeil(o, o + Fzp, farbe=KRAFT, lw=1.6,
            label=r"$\vec F_\tx{ZP} = m\vec a$", z=7)
    s.winkelbogen(o, 90, 90 + al, r=0.6, label=r"$\alpha$")
    kugel(s, o, 0.12, farbe=mische(TEXT, (1, 1, 1), 0.35), z=8)
    return s


@abbildung("gravitation")
def gravitation():
    s = Skizze("gravitation")
    A, B = P(0, 0), P(5.5, 0)
    kugel(s, A, 0.5)
    kugel(s, B, 0.38)
    s.text(A, r"$m_1$", anker="c")
    s.text(B, r"$m_2$", anker="c")
    s.hilfslinie([P(0, 0.55), P(0, 0.95)])
    s.hilfslinie([P(5.5, 0.43), P(5.5, 0.95)])
    s.pfeil(P(0, 0.8), P(5.5, 0.8), farbe=mische(ORT, (1, 1, 1), 0.3),
            label=r"$\vec r_{12}$", wo="mitte", z=5)
    s.pfeil(P(5.12, 0), P(3.72, 0), farbe=KRAFT, label=r"$\vec F_{1\to2}$",
            wo="mitte", z=7)
    s.pfeil(P(0.5, 0), P(1.9, 0), farbe=KRAFT, label=r"$\vec F_{2\to1}$",
            wo="mitte-r", z=7)
    s.pfeil(P(5.88, 0), P(6.5, 0), farbe=TEXT, lw=0.8,
            label=r"$\uv r_{12}$", z=7)
    return s


@abbildung("schwarzes-loch")
def schwarzes_loch():
    s = Skizze("schwarzes-loch")
    s.verlauf(geo.kreis(P(0, 0), 0.45), c1=mische(TEXT, (1, 1, 1), 0.45),
              c2=(0, 0, 0), richtung=(0.3, -1), z=2)
    s.text(P(0, -0.55), r"Schwarzes Loch", anker="s")
    from abb.figur import figur
    pl = dict(rumpf=0, oberarm_v=-170, unterarm_v=-178, oberarm_h=172,
              unterarm_h=178, oberschenkel_v=-176, unterschenkel_v=-180,
              oberschenkel_h=176, unterschenkel_h=180, fuss_v=-90,
              fuss_h=-90)
    g = figur(s, P(3.72, 0), pl, H=1.4, z=4)
    xf = min(g["ferse_v"][0], g["ferse_h"][0]) - 0.04
    xk = g["kopf"][0] + 0.09
    s.pfeil(P(xf, -0.55), P(xf - 1.5, -0.55), farbe=KRAFT,
            label=r"$\vec F_\tx{Füsse}$", wo="mitte", z=7)
    s.pfeil(P(xk, 0.55), P(xk - 0.85, 0.55), farbe=KRAFT,
            label=r"$\vec F_\tx{Kopf}$", wo="mitte-r", z=7)
    s.pfeil(P(4.95, -1.35), P(5.55, -1.35), farbe=KRAFT_HELL, z=7)
    s.pfeil(P(2.65, -1.35), P(2.05, -1.35), farbe=KRAFT_HELL, z=7)
    s.text(P(3.8, -1.35), r"Gezeitenkräfte", anker="c", farbe=KRAFT)
    return s


@abbildung("gezeiten")
def gezeiten():
    s = Skizze("gezeiten")
    R = 1.3
    s.flaeche(geo.ellipse(P(0, 0), 1.75, 1.42), farbe=WASSER, kontur=None,
              z=0.5)
    kugel(s, P(0, 0), R, farbe=mische(GESCHW, (1, 1, 1), 0.45), z=1)
    s.text(P(-0.45, 0.35), r"Erde", anker="c")
    for t in range(0, 360, 30):
        a = np.radians(t)
        p = R * geo.richtung(t)
        s.pfeil(p, p + P(1.1 * np.cos(a), -0.55 * np.sin(a)), farbe=KRAFT,
                lw=0.8, klein=True, z=7)
    M = P(6.2, 0)
    kugel(s, M, 0.3, farbe=mische(TEXT, (1, 1, 1), 0.6), z=2)
    s.text(M + P(0, -0.4), r"Mond", anker="s")
    s.text(P(2.6, 0.12), r"$\vec F_\tx{Gez}$", anker="ne", farbe=KRAFT)
    s.hilfslinie([P(3.6, 0), P(5.85, 0)])
    s.hilfslinie([P(0, -1.5), P(0, -2.05)])
    s.hilfslinie([P(6.2, -0.75), P(6.2, -2.05)])
    s.mass(P(0, -1.9), P(6.2, -1.9), r"$r_S$", versatz=0, abstand=0.06,
           anker="s")
    s.punkt(P(0, 0), z=8)
    s.text(P(0.06, -0.06), r"$S$", anker="se")
    s.pfeil(P(5.0, 0.35), P(4.2, 0.35), farbe=TEXT, lw=0.9,
            label=r"$\uv r$", wo="mitte-r", z=7)
    return s


def _rauprofil(x, rng, n=26, h=0.16, w=0.07):
    """Raue Oberfläche: unregelmässige Spitzen (Gaussbuckel) auf einer Linie."""
    y = np.zeros_like(x)
    mitten = np.sort(rng.uniform(x[0], x[-1], n))
    for m in mitten:
        hoehe = h * rng.uniform(0.35, 1.0)
        breite = w * rng.uniform(0.7, 1.5)
        y += hoehe * np.exp(-((x - m) / breite) ** 2)
    return y


@abbildung("reibung-mikro")
def reibung_mikro():
    s = Skizze("reibung-mikro")
    B, H = 4.2, 0.8                       # Breite, Körperhöhe
    x = np.linspace(0, B, 900)
    rng = np.random.default_rng(11)
    yl0 = _rauprofil(x, rng)              # Spitzen des unteren Körpers (nach oben)
    yu0 = 0.55 - _rauprofil(x, rng)       # Spitzen des oberen Körpers (nach unten)
    rand = (x > 0.08) & (x < B - 0.08)
    oben_farbe = mische(BESCHL, (1, 1, 1), 0.72)
    for i, (dx, quant, FN) in enumerate(((0.0, 0.025, 0.75),
                                         (5.4, 0.12, 1.35))):
        xx = x + dx
        spalt = (yu0 - yl0)[rand]
        d0 = np.quantile(spalt, quant)
        yu = yu0 - d0
        kontakt = (yu < yl0) & rand
        mitte = 0.5 * (yu + yl0)
        yl = np.where(kontakt, mitte, yl0)
        yo = np.where(kontakt, mitte, yu)
        unten = np.vstack([np.column_stack([xx, yl]),
                           [[xx[-1], -H], [xx[0], -H]]])
        top = yo.max() + H
        oben = np.vstack([np.column_stack([xx, yo]),
                          [[xx[-1], top], [xx[0], top]]])
        s.flaeche(unten, farbe=KOERPER, kontur=KONTUR, z=1)
        s.flaeche(oben, farbe=oben_farbe, kontur=KONTUR, z=1.2)
        idx = np.flatnonzero(kontakt)
        if idx.size:
            gruppen = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
            for g in gruppen:
                a, b = max(g[0] - 1, 0), min(g[-1] + 1, len(x) - 1)
                seg = np.column_stack([xx[a:b + 1], mitte[a:b + 1]])
                if np.ptp(seg[:, 0]) < 0.04:
                    xm0 = seg[:, 0].mean()
                    seg = np.array([[xm0 - 0.02, seg[0, 1]],
                                    [xm0 + 0.02, seg[0, 1]]])
                s.linie(seg, farbe=KRAFT, lw=2.4, z=4)
        xm = xx[0] + B / 2
        s.pfeil(P(xm, top + 0.12 + FN), P(xm, top + 0.12), farbe=KRAFT,
                label=r"$\vec F_N$", wo="mitte", abstand=0.2, z=6)
        s.text(P(xm, -H - 0.15),
               ("kleine" if i == 0 else "grosse") + r" Normalkraft",
               anker="s")
    return s


@abbildung("gezeiten-zerlegung")
def gezeiten_zerlegung():
    """Inhomogenes Feld = homogenes Feld (Wert am Schwerpunkt) + Gezeitenfeld."""
    s = Skizze("gezeiten-zerlegung")
    dy = 1.25                              # Abstand der Körper
    ys = (dy, 0.0, -dy)                    # oben, Schwerpunkt, unten
    # Zentralmasse liegt unten: Kraft wächst nach unten (1/r^2, r_S = 3 dy)
    rS = 4.0 * dy
    f0 = 0.85
    F = [f0 * (rS / (rS + y)) ** 2 for y in ys]
    spalten = ((0.0, F, r"inhomogenes Feld"),
               (3.4, [f0] * 3, r"homogenes Feld"),
               (6.8, [F[i] - f0 for i in range(3)], r"Gezeitenkraft"))
    for xs, kraefte, titel in spalten:
        s.flaeche([P(xs - 0.75, -dy - 1.75), P(xs + 0.75, -dy - 1.75),
                   P(xs + 0.75, dy + 0.6), P(xs - 0.75, dy + 0.6)],
                  farbe=mische(KOERPER_HELL, (1, 1, 1), 0.4), kontur=HILF,
                  lw=0.5, z=0.5)
        klotz(s, P(xs, ys[0] - 0.22), 0.5, 0.44, z=3)
        kugel(s, P(xs, ys[1]), 0.2, farbe=mische(BESCHL, (1, 1, 1), 0.3), z=3)
        kugel(s, P(xs, ys[2]), 0.24, z=3)
        for y, f, name in zip(ys, kraefte,
                              (r"r_S-\Delta r", r"r_S", r"r_S+\Delta r")):
            if abs(f) > 0.03:
                s.pfeil(P(xs + 0.35, y), P(xs + 0.35, y - f), farbe=KRAFT,
                        z=6)
        s.text(P(xs, -dy - 1.9), titel, anker="s")
    s.text(P(1.7, 0.0), r"$=$", anker="c", groesse=16)
    s.text(P(5.1, 0.0), r"$+$", anker="c", groesse=16)
    s.text(P(-0.3, 0.0), r"$S$", anker="w")
    s.pfeil(P(-1.2, dy + 0.3), P(-1.2, -dy - 1.1), farbe=HILF, lw=0.7,
            klein=True, label=r"$m_2$", wo="ende", anker="s")
    return s
