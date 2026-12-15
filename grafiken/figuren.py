#!/usr/bin/env python3
"""Abbildungen des Skripts im einheitlichen Stil (Bibliothek ``abb``).

Aufruf aus dem Hauptverzeichnis:

    python3 grafiken/figuren.py              # alle
    python3 grafiken/figuren.py kegel-schwerpunkt schiefe-ebene

Ausgabe: Vektor-PDFs in ``abbildungen/pdf/``. Sie liegen im Repository,
damit das Skript ohne Python (z. B. auf Overleaf) kompiliert.
"""
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from abb import ALLE, Graph, Skizze, abbildung, geo, raum  # noqa: E402
import kap1  # noqa: E402,F401
import kap2  # noqa: E402,F401
import kap3  # noqa: E402,F401
import kap4  # noqa: E402,F401
import kap5  # noqa: E402,F401
import kap6  # noqa: E402,F401
import kap7  # noqa: E402,F401
import anhang  # noqa: E402,F401
from abb.stil import (AKZENT, DREH, ENERGIE, HILF, KONTUR, KOERPER,  # noqa
                      KOERPER_DUNKEL, KOERPER_HELL, KRAFT, LW_ACHSE,
                      LW_HILF, LW_KURVE, LW_MASS, METALL, METALL_DUNKEL,
                      METALL_HELL, ORT, STRICH_HILF, STRICH_VERDECKT, TEXT,
                      mische)

P = geo.P


# ======================================================================
# Kapitel 5: Schwerpunkt des Kegels
# ======================================================================
@abbildung("kegel-schwerpunkt")
def kegel_schwerpunkt():
    s = Skizze("kegel-schwerpunkt")
    ans = raum.Ansicht(el=16)
    R0, h = 1.9, 4.4
    za, zb = 1.55, 1.85                 # Scheibe der Dicke dz
    raum.kegel(s, ans, R0, h)
    ra, rb = raum.kegelstumpf_band(s, ans, R0, h, za, zb, AKZENT, KONTUR, z=3)
    # Kanten der Scheibe: unten nur vorne sichtbar, Deckfläche ganz
    s.linie(ans.kreis(za, ra, 180, 360), farbe=ORT, lw=0.7, z=4)
    deck = ans.kreis(zb, rb, 0, 360)
    s.flaeche(deck, farbe=mische(AKZENT, (1, 1, 1), 0.55), kontur=ORT,
              lw=0.7, z=3.5, alpha=0.92)
    # Achse: aussen durchgezogen, im Körper verdeckt
    unten, oben = ans.p(0, 0, -0.75), ans.p(0, 0, h + 0.85)
    s.hilfslinie([ans.p(0, 0, 0), ans.p(0, 0, h)], z=2.5)
    s.linie([unten, ans.p(0, 0, 0)], farbe=TEXT, lw=LW_ACHSE, z=4)
    s.pfeil(ans.p(0, 0, h), oben, farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$z$", z=4)
    # Radius R(z) in der Schnittfläche, bis zum Mantel
    mz = ans.p(0, 0, zb)
    s.pfeil(mz, ans.p(rb, 0, zb), farbe=ORT, lw=0.8, klein=True, z=5)
    s.punkt(mz, r=0.035, z=6)
    s.text(ans.p(rb + 0.95, 0, zb + 0.42), r"$R(z)$", anker="w", farbe=ORT)
    s.linie([ans.p(rb * 0.75, 0, zb) + P(0, 0.03),
             ans.p(rb + 0.2, 0, zb + 0.42)], farbe=ORT, lw=0.45, z=5)
    # Dicke dz rechts aussen
    xr = R0 + 0.55
    for zz, rr in ((za, ra), (zb, rb)):
        s.linie([ans.p(rr + 0.08, 0, zz), ans.p(xr + 0.12, 0, zz)],
                farbe=HILF, lw=LW_MASS, z=2, kappe="butt")
    s.mass(ans.p(xr, 0, za), ans.p(xr, 0, zb), None, hilfslinien=False)
    s.text(ans.p(xr + 0.12, 0, (za + zb) / 2), r"$\dd z$", anker="e")
    # Höhe h links, an Spitze und Grundfläche ausgerichtet
    s.mass(ans.p(-R0, 0, 0), ans.p(-R0, 0, h), r"$h$", versatz=0.45 + 0)
    s.linie([ans.p(-0.06, 0, h), ans.p(-R0 - 0.57, 0, h)], farbe=HILF,
            lw=LW_MASS, z=2, kappe="butt")
    # Grundradius R0 unten
    s.mass(ans.p(0, 0, 0), ans.p(R0, 0, 0), r"$R_0$", versatz=-0.95)
    # Schwerpunkt
    zs = ans.p(0, 0, h / 4)
    d = 0.09
    for a, b in ((P(-d, -d), P(d, d)), (P(-d, d), P(d, -d))):
        s.linie([zs + a, zs + b], farbe=KRAFT, lw=1.2, z=7)
    s.linie([zs + P(0.16, 0), ans.p(R0 + 0.65, 0, h / 4)], farbe=KRAFT,
            lw=0.45, z=6)
    s.text(ans.p(R0 + 0.72, 0, h / 4), r"$z_S = h/4$", anker="e",
           farbe=KRAFT)
    return s


# ======================================================================
# Kapitel 3: Schiefe Ebene
# ======================================================================
@abbildung("schiefe-ebene")
def schiefe_ebene():
    s = Skizze("schiefe-ebene")
    a = 30.0
    L = 6.2
    H = L * np.tan(np.radians(a))
    A, B, C = P(0, 0), P(L, 0), P(0, H)
    s.boden(P(-0.2, 0), P(L + 0.4, 0))
    s.verlauf([A, B, C], c1=KOERPER_HELL, c2=KOERPER, richtung=(0.3, 1),
              z=1)
    s.winkelbogen(B, 180 - a, 180, r=0.95, label=r"$\alpha$")
    # Klotz auf der Ebene
    t = geo.einheit(B - C)               # hangabwärts
    nrm = P(-t[1], t[0]) * -1            # aus der Ebene heraus
    nrm = geo.einheit(P(np.sin(np.radians(a)), np.cos(np.radians(a))))
    b, hk = 1.15, 0.8
    K = C + 0.38 * (B - C)               # Mitte der Kontaktfläche
    ecken = [K - b / 2 * t, K + b / 2 * t, K + b / 2 * t + hk * nrm,
             K - b / 2 * t + hk * nrm]
    s.verlauf(ecken, c1=mische(KOERPER, (1, 1, 1), 0.2), c2=KOERPER_DUNKEL,
              richtung=t + nrm * 0.3, z=3)
    S = K + hk / 2 * nrm
    FG = 1.9
    # Gewichtskraft in S, Normalkraft an der Kontaktfläche (Betrag F_G cos a)
    s.pfeil(S, S + P(0, -FG), farbe=KRAFT, label=r"$\vec F_G$", wo="ende",
            anker="n", abstand=0.0) if False else None
    s.pfeil(S, S + P(0, -FG), farbe=KRAFT, label=r"$\vec F_G$",
            wo="mitte-r", abstand=0.12, z=7)
    FN = FG * np.cos(np.radians(a))
    s.pfeil(K, K + FN * nrm, farbe=KRAFT, label=r"$\vec F_N$", wo="ende",
            z=7)
    s.punkt(S, r=0.05, z=8)
    s.text(S + P(-0.12, 0.08), r"$S$", anker="sw")
    # Zerlegung rechts daneben, gleicher Massstab
    O = P(L + 1.9, H * 0.92)
    G = O + P(0, -FG)
    Fh = FG * np.sin(np.radians(a)) * t
    Fa = -FG * np.cos(np.radians(a)) * nrm
    s.hilfslinie([O + Fh, G], z=2)
    s.hilfslinie([O + Fa, G], z=2)
    s.pfeil(O, G, farbe=KRAFT, label=r"$\vec F_G$", wo="ende", z=7)
    s.pfeil(O, O + Fh, farbe=mische(KRAFT, (1, 1, 1), 0.3),
            label=r"$\vec F_\tx{Hang}$", wo="ende", z=6)
    s.pfeil(O, O + Fa, farbe=mische(KRAFT, (1, 1, 1), 0.3),
            label=r"$\vec F_A$", wo="ende", z=6)
    s.rechter_winkel(O, Fh, Fa, s=0.22)
    s.winkelbogen(O, geo.winkel(Fa), -90, r=0.75, label=r"$\alpha$",
                  label_r=0.52)
    s.punkt(O, r=0.05)
    return s


# ======================================================================
# Kapitel 6: Torsionspendel
# ======================================================================
@abbildung("torsionspendel")
def torsionspendel():
    s = Skizze("torsionspendel")
    ans = raum.Ansicht(el=22)
    R, d = 1.75, 0.32
    z_decke = 3.9
    # Halterung
    s.boden(P(-1.2, z_decke * np.cos(ans.el)), P(1.2, z_decke *
            np.cos(ans.el)), seite=1)
    # Draht
    top = ans.p(0, 0, z_decke)
    s.linie([ans.p(0, 0, d), top], farbe=METALL_DUNKEL, lw=1.3, z=5)
    # Scheibe
    raum.zylinder(s, ans, R, d, z0=0, z=1)
    # Ruhelage und Auslenkung in der Deckfläche
    w0, w1 = -25, -78
    mitte = ans.p(0, 0, d)
    s.hilfslinie([mitte, ans.p(R * np.cos(np.radians(w0)),
                               R * np.sin(np.radians(w0)), d)], z=4)
    s.linie([mitte, ans.p(R * np.cos(np.radians(w1)),
                          R * np.sin(np.radians(w1)), d)], farbe=ORT,
            lw=1.2, z=4)
    s.drehpfeil(mitte, 1.05, w0, w1, ry=1.05 * np.sin(ans.el), farbe=DREH,
                lw=0.9, z=5, klein=True)
    wm = np.radians((w0 + w1) / 2)
    s.text(ans.p(1.32 * np.cos(wm), 1.32 * np.sin(wm), d), r"$\varphi$",
           anker="c", farbe=DREH)
    s.punkt(mitte, r=0.04, z=6)
    # Rückstellendes Drehmoment um den Draht, Gegensinn zu phi
    zm = 2.05
    m = ans.p(0, 0, zm)
    rx = 0.55
    s.drehpfeil(m, rx, 205, 335, ry=rx * np.sin(ans.el), farbe=DREH,
                lw=1.0, z=6, klein=True)
    s.text(m + P(-rx - 0.12, 0.02), r"$M = -D\varphi$", anker="w",
           farbe=DREH)
    s.text(ans.p(0.12, 0, 3.15), r"Draht ($D$)", anker="e")
    s.text(ans.p(R + 0.15, 0, d / 2), r"$I$", anker="e")
    return s


# ======================================================================
# Kapitel 6: Schwingfall (Graph)
# ======================================================================
@abbildung("schwingfall")
def schwingfall():
    s = Skizze("schwingfall")
    g = Graph(s, 0, 0.72, 1.75)
    dl, w = 0.18, 2.0
    t = np.linspace(0, 14, 1200)
    huelle = mische(KRAFT, (1, 1, 1), 0.15)
    for sg in (1, -1):
        g.kurve(t, sg * np.exp(-dl * t), farbe=huelle, lw=0.8,
                strich=(0, (4, 2.4)), z=3)
    g.kurve(t, np.exp(-dl * t) * np.cos(w * t), farbe=ORT, lw=LW_KURVE, z=4)
    g.achsen(0, 15.0, -1.18, 1.28, r"$t$", r"$x$")
    tau = 1 / dl
    e1 = np.exp(-1)
    s.hilfslinie([g(tau, -1.0), g(tau, e1)])
    s.hilfslinie([g(0, e1), g(tau, e1)])
    s.hilfslinie([g(0, 1), g(0.35, 1)])
    s.text(g(-0.18, e1), r"$A_0/e$", anker="w")
    s.text(g(-0.18, 1), r"$A_0$", anker="w")
    s.text(g(tau, -1.06), r"$\tau_A = 1/\delta$", anker="s")
    s.text(g(8.6, 0.33), r"$\pm A_0\,e^{-\delta t}$", anker="sw",
           farbe=huelle)
    return s


# ======================================================================
# Vorschau: gerenderte 3D-Variante der schiefen Ebene
# ======================================================================
@abbildung("schiefe-ebene-3d")
def schiefe_ebene_3d():
    from abb import render
    s = Skizze("schiefe-ebene-3d")
    ans = raum.Ansicht(art="kavalier", k=0.42, psi=32)
    a = np.radians(30.0)
    L = 6.2
    H = L * np.tan(a)
    tiefe = 2.2
    sz = render.Szene(ans, boden_z=0.0, schattenstaerke=0.35,
                      licht=(0.35, -0.6, 0.8))
    keil = render.prisma([(0, 0), (L, 0), (0, H)], -tiefe / 2, tiefe / 2,
                         rund=0.03)
    sz.add(keil, (0.86, 0.84, 0.80), glanz=0.06)
    t3 = np.array([np.cos(a), 0, -np.sin(a)])
    n3 = np.array([np.sin(a), 0, np.cos(a)])
    b, hk, tk = 1.15, 0.8, 1.0
    C3 = np.array([0, 0, H])
    K3 = C3 + 0.38 * L / np.cos(a) * t3
    S3 = K3 + hk / 2 * n3
    rot = np.column_stack([t3, [0, 1, 0], n3])
    sz.add(render.quader(S3, (b / 2, tk / 2, hk / 2), rund=0.05, rot=rot),
           (0.36, 0.52, 0.76), glanz=0.35)
    rgba, ext = sz.render(-0.6, L + 1.6, -0.6, H + 1.3, dpi=300)
    s.bild(rgba, ext)
    S = ans.p(*S3)
    K = ans.p(*K3)
    FG = 1.9
    nrm = geo.einheit(ans.p(*n3) - ans.p(0, 0, 0))
    s.pfeil(S, S + P(0, -FG), farbe=KRAFT, label=r"$\vec F_G$",
            wo="mitte-r", abstand=0.12, z=7)
    s.pfeil(K, K + FG * np.cos(a) * nrm, farbe=KRAFT, label=r"$\vec F_N$",
            z=7)
    s.punkt(S, r=0.05, z=8)
    s.text(S + P(-0.1, 0.1), r"$S$", anker="nw")
    s.linie([ans.p(-0.4, -tiefe / 2, 0), ans.p(L + 1.0, -tiefe / 2, 0)],
            farbe=KONTUR, lw=0.8, z=0.6)
    B = ans.p(L, -tiefe / 2, 0)
    s.winkelbogen(B, 150, 180, r=1.0, label=r"$\alpha$")
    return s


@abbildung("kegel-schwerpunkt-3d")
def kegel_schwerpunkt_3d():
    from abb import render
    s = Skizze("kegel-schwerpunkt-3d")
    ans = raum.Ansicht(el=16)
    R0, h = 1.9, 4.4
    za, zb = 1.55, 1.85
    sz = render.Szene(ans, boden_z=None)
    sz.add(render.kegelstumpf((0, 0, 0), h - 1e-3, R0, 0.0), (0.74, 0.81, 0.91),
           glanz=0.18)
    ra, rb = R0 * (1 - za / h), R0 * (1 - zb / h)
    sz.add(render.kegelstumpf((0, 0, za), zb - za, ra + 0.012, rb + 0.012),
           (0.30, 0.48, 0.78), glanz=0.3)
    rgba, ext = sz.render(-R0 - 0.2, R0 + 0.2, -0.7, h * np.cos(ans.el) + 0.2,
                          dpi=300)
    s.bild(rgba, ext)
    # Schnittfläche bei z + dz (durchscheinend) mit Radius R(z)
    deck = ans.kreis(zb, rb + 0.012, 0, 360)
    s.flaeche(deck, farbe=mische(AKZENT, (1, 1, 1), 0.35), kontur=ORT,
              lw=0.6, z=3.5, alpha=0.8)
    s.linie(ans.kreis(0, R0, 0, 180), farbe=KONTUR, lw=0.45,
            strich=STRICH_VERDECKT, z=3, kappe="butt")
    unten, oben = ans.p(0, 0, -0.75), ans.p(0, 0, h + 0.85)
    s.hilfslinie([ans.p(0, 0, 0), ans.p(0, 0, h)], z=2.5)
    s.linie([unten, ans.p(0, 0, -0.02)], farbe=TEXT, lw=LW_ACHSE, z=4)
    s.pfeil(ans.p(0, 0, h + 0.02), oben, farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$z$", z=4)
    mz = ans.p(0, 0, zb)
    s.pfeil(mz, ans.p(rb, 0, zb), farbe=ORT, lw=0.8, klein=True, z=5)
    s.punkt(mz, r=0.035, z=6)
    bes = object()
    ziel = ans.p(R0 * 0.95, 0, zb + 1.0)
    s.linie([ans.p(rb * 0.62, 0, zb) + P(0, 0.02), ziel], farbe=ORT, lw=0.45,
            z=5, besitzer=bes)
    s.text(ziel + P(0.03, 0.0), r"$R(z)$", anker="ne", farbe=ORT,
           besitzer=bes)
    xr = R0 + 0.55
    bes = object()
    for zz, rr in ((za, ra), (zb, rb)):
        s.linie([ans.p(rr + 0.1, 0, zz), ans.p(xr + 0.12, 0, zz)],
                farbe=HILF, lw=LW_MASS, z=2, kappe="butt", besitzer=bes)
    s.mass(ans.p(xr, 0, za), ans.p(xr, 0, zb), None, hilfslinien=False)
    s.text(ans.p(xr + 0.16, 0, (za + zb) / 2), r"$\dd z$", anker="e",
           besitzer=bes)
    s.linie([ans.p(-0.06, 0, h), ans.p(-R0 - 0.57, 0, h)], farbe=HILF,
            lw=LW_MASS, z=2, kappe="butt")
    s.mass(ans.p(-R0, 0, 0), ans.p(-R0, 0, h), r"$h$", versatz=0.45)
    s.mass(ans.p(0, 0, 0), ans.p(R0, 0, 0), r"$R_0$", versatz=-0.95)
    zs = ans.p(0, 0, h / 4)
    dd = 0.09
    for a_, b_ in ((P(-dd, -dd), P(dd, dd)), (P(-dd, dd), P(dd, -dd))):
        s.linie([zs + a_, zs + b_], farbe=KRAFT, lw=1.3, z=7)
    bes = object()
    s.linie([zs + P(0.16, 0), ans.p(R0 + 0.65, 0, h / 4)], farbe=KRAFT,
            lw=0.45, z=6, besitzer=bes)
    s.text(ans.p(R0 + 0.72, 0, h / 4), r"$z_S = h/4$", anker="e",
           farbe=KRAFT, besitzer=bes)
    return s


@abbildung("torsionspendel-3d")
def torsionspendel_3d():
    from abb import render
    s = Skizze("torsionspendel-3d")
    ans = raum.Ansicht(el=22)
    R, d = 1.75, 0.32
    zd = 3.9
    sz = render.Szene(ans, boden_z=None)
    sz.add(render.zylinder((0, 0, d / 2), R, d / 2, rund=0.04),
           (0.62, 0.70, 0.84), glanz=0.35, haerte=60)
    sz.add(render.stab((0, 0, d), (0, 0, zd), 0.03), (0.55, 0.56, 0.6),
           glanz=0.6, haerte=80)
    sz.add(render.quader((0, 0, zd + 0.1), (0.9, 0.35, 0.1), rund=0.02),
           (0.52, 0.53, 0.57), glanz=0.4, haerte=50)
    sz.add(render.zylinder((0, 0, d + 0.06), 0.09, 0.06, rund=0.01),
           (0.5, 0.5, 0.55), glanz=0.5)
    rgba, ext = sz.render(-R - 0.1, R + 0.1, -0.9, zd * np.cos(ans.el) + 0.5,
                          dpi=300)
    s.bild(rgba, ext)
    w0, w1 = -25, -78
    mitte = ans.p(0, 0, d)
    rand = lambda w: ans.p(R * 0.96 * np.cos(np.radians(w)),  # noqa: E731
                           R * 0.96 * np.sin(np.radians(w)), d)
    s.hilfslinie([mitte, rand(w0)], z=4, farbe=TEXT)
    s.linie([mitte, rand(w1)], farbe=ORT, lw=1.3, z=4)
    s.drehpfeil(mitte, 1.05, w0, w1, ry=1.05 * np.sin(ans.el), farbe=DREH,
                lw=1.0, z=5)
    wm = np.radians((w0 + w1) / 2)
    s.text(ans.p(1.3 * np.cos(wm), 1.3 * np.sin(wm), d) + P(0.1, -0.16),
           r"$\varphi$", anker="c", farbe=DREH)
    m = ans.p(0, 0, 2.05)
    rx = 0.55
    s.drehpfeil(m, rx, 205, 335, ry=rx * np.sin(ans.el), farbe=DREH,
                lw=1.1, z=6)
    s.text(m + P(-rx - 0.12, 0.02), r"$M = -D\varphi$", anker="w",
           farbe=DREH)
    s.text(ans.p(0.14, 0, 3.15), r"Draht ($D$)", anker="e")
    s.text(ans.p(R + 0.15, 0, d / 2), r"$I$", anker="e")
    return s


# ======================================================================
def main(namen):
    namen = namen or list(ALLE)
    gesamt = 0
    for n in namen:
        sk = ALLE[n]()
        b = sk.speichern()
        gesamt += len(b)
        print(f"{n}: {'ok' if not b else f'{len(b)} Befunde'}")
    return gesamt


if __name__ == "__main__":
    main(sys.argv[1:])
