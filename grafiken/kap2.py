"""Abbildungen Kapitel 2 (Kinematik)."""
import numpy as np

from abb.skizze import anker_fuer
from abb import Graph, Skizze, abbildung, geo, raum
from abb.stil import (BESCHL, GESCHW, HILF, KONTUR, KOERPER, KOERPER_HELL,  # noqa
                      LW_ACHSE, LW_BAHN, ORT, TEXT, mische)

P = geo.P
BAHN = mische(TEXT, (1, 1, 1), 0.2)


def achsen3d(s, ans, lx, ly, lz, labels=("x", "y", "z"), ursprung="O"):
    o = ans.p(0, 0, 0)
    for e, L, lab in (((1, 0, 0), lx, labels[0]), ((0, 1, 0), ly, labels[1]),
                      ((0, 0, 1), lz, labels[2])):
        s.pfeil(o, ans.p(*(np.array(e) * L)), farbe=TEXT, lw=LW_ACHSE,
                klein=True, label=f"${lab}$", z=4)
    if ursprung:
        s.text(o + P(0.06, -0.12), f"${ursprung}$", anker="s")


@abbildung("ortsvektor")
def ortsvektor():
    s = Skizze("ortsvektor")
    ans = raum.Ansicht(el=20, az=122)
    achsen3d(s, ans, 2.4, 4.8, 3.3)
    # räumliche Bahnkurve über der x-y-Ebene
    t = np.linspace(0, 1, 300)
    kurve3 = np.column_stack([1.9 - 1.2 * t, -0.6 + 4.6 * t,
                              1.4 + 1.3 * np.sin(np.pi * t) - 0.3 * t])
    kurve = np.array([ans.p(*q) for q in kurve3])
    s.linie(kurve, farbe=BAHN, lw=LW_BAHN, z=3)
    s.text(kurve[-1] + P(0.12, 0), r"$\Gamma$", anker="e")
    i1, i2 = 70, 225
    o = ans.p(0, 0, 0)
    for i in (i1, i2):
        q3 = kurve3[i]
        fuss = ans.p(q3[0], q3[1], 0)
        s.hilfslinie([kurve[i], fuss], z=2)
        s.hilfslinie([o, fuss], z=2)
    s.pfeil(o, kurve[i1], farbe=ORT, label=r"$\vec r_1$", wo="mitte",
            abstand=0.3, z=6)
    s.pfeil(o, kurve[i2], farbe=ORT, label=r"$\vec r_2$", wo="mitte-r", z=6)
    for i in (i1, i2):
        s.punkt(kurve[i], z=8)
    s.text(kurve[i1] + P(-0.1, 0.1), r"$t_1$", anker="nw")
    s.text(kurve[i2] + P(0.1, 0.1), r"$t_2$", anker="ne")
    s.pfeil(kurve[i1], kurve[i2], farbe=mische(ORT, (0, 0, 0), 0.25),
            label=r"$\Delta\vec r_{12}$", wo="mitte-r", strich=(0, (4, 2)),
            z=6)
    return s


@abbildung("weg-verschiebung")
def weg_verschiebung():
    s = Skizze("weg-verschiebung")
    A, B = P(0, 0), P(4.6, 0.8)
    kurve = geo.bezier(A, P(1.0, 2.0), P(3.0, 2.3), B)
    s.linie(kurve, farbe=BAHN, lw=LW_BAHN, z=3)
    s.pfeil(A, B, farbe=ORT, label=r"$\Delta\vec r_{AB}$", wo="mitte-r",
            z=6)
    anteile = np.linspace(0, 1, 8)
    pts = [geo.bogenpunkt(kurve, a)[0] for a in anteile]
    for p in pts[1:-1]:
        s.punkt(p, farbe=GESCHW, r=0.045)
    # ein Wegstück hervorheben
    p3, p4 = pts[2], pts[3]
    sel = kurve[[k for k in range(len(kurve)) if
                 geo.laenge(kurve[k] - A) >= 0]]
    s.linie([p3, p4], farbe=GESCHW, lw=2.2, z=4)
    mid, tg = geo.bogenpunkt(kurve, (anteile[2] + anteile[3]) / 2)
    nrm = P(-tg[1], tg[0])
    s.text(mid + 0.14 * nrm, r"$\Delta s_i$", anker="nw", farbe=GESCHW)
    s.punkt(A, z=8)
    s.punkt(B, z=8)
    s.text(A + P(-0.08, -0.08), r"$A$", anker="sw")
    s.text(B + P(0.08, -0.08), r"$B$", anker="se")
    s.text(P(5.0, 1.9), r"$\displaystyle \Delta s_{AB} = \sum_i\Delta s_i"
           r"\;\ge\; \abs{\Delta\vec r_{AB}}$", anker="e")
    return s


@abbildung("bogenmass")
def bogenmass():
    s = Skizze("bogenmass")
    R, phi = 2.6, 50
    O = P(0, 0)
    sektor = np.vstack([[O], geo.kreis(O, R, 0, phi, 80)])
    s.verlauf(sektor, c1=KOERPER_HELL, c2=KOERPER, richtung=(1, 1),
              kontur=None, z=1)
    s.hilfslinie(geo.kreis(O, R, phi, 125, 60))
    s.linie([O, P(R, 0)], farbe=KONTUR, z=3)
    s.linie([O, R * geo.richtung(phi)], farbe=KONTUR, z=3)
    s.text(P(R / 2, -0.1), r"$R$", anker="s")
    s.linie(geo.kreis(O, R, 0, phi, 80), farbe=ORT, lw=2.0, z=4)
    s.text((R + 0.16) * geo.richtung(phi / 2), r"$s$", anker="e",
           farbe=ORT)
    s.winkelbogen(O, 0, phi, r=1.0, label=r"$\varphi$", label_r=0.66)
    s.punkt(O)
    s.text(P(R + 0.9, 1.15), r"$\varphi = \dfrac sR$", anker="e")
    return s


@abbildung("geschwindigkeit")
def geschwindigkeit():
    s = Skizze("geschwindigkeit")
    k = 1.3
    f = lambda x: 1.6 - 0.18 * (x - 2.6) ** 2          # noqa: E731
    df = lambda x: -0.36 * (x - 2.6)                    # noqa: E731
    x = np.linspace(-0.3, 5.3, 200)
    s.linie(np.column_stack([x, f(x)]) * k, farbe=BAHN, lw=LW_BAHN, z=3)
    s.text(P(5.3, f(5.3)) * k + P(0.1, 0), r"$\Gamma$", anker="e")
    Pp = P(0.6, f(0.6)) * k
    Q1 = P(4.4, f(4.4)) * k
    Q2 = P(2.4, f(2.4)) * k
    s.pfeil(Pp, Q1, farbe=mische(ORT, (1, 1, 1), 0.55), z=5,
            label=r"$\Delta\vec r$", wo="mitte-r")
    b2 = s.pfeil(Pp, Q2, farbe=mische(ORT, (1, 1, 1), 0.25), z=5)
    # Beschriftung weiter vorne, wo Delta r' und Delta r auseinanderliegen
    d2 = geo.einheit(Q2 - Pp)
    n2 = np.array([d2[1], -d2[0]])
    s.text(Pp + 0.75 * (Q2 - Pp) + 0.11 * n2, r"$\Delta\vec r\,'$",
           anker=anker_fuer(n2), farbe=mische(ORT, (1, 1, 1), 0.25),
           besitzer=b2)
    tg = geo.einheit(P(1, df(0.6)))
    s.hilfslinie([Pp - 0.75 * tg, Pp + 3.6 * tg])
    s.pfeil(Pp, Pp + 1.5 * tg, farbe=GESCHW, lw=1.4, z=7)
    s.text(Pp + 1.0 * tg + P(-0.12, 0.12), r"$\vec v(t)$", anker="nw",
           farbe=GESCHW)
    s.punkt(Pp, z=8)
    s.text(Pp + P(0.05, -0.12), r"$t$", anker="se")
    for q, lab in ((Q2, r"$t+\Delta t'$"), (Q1, r"$t+\Delta t$")):
        s.punkt(q, z=8)
        s.text(q + P(0.08, 0.08), lab, anker="ne")
    return s


@abbildung("beschleunigung-richtung")
def beschleunigung_richtung():
    s = Skizze("beschleunigung-richtung")
    # (a) nur der Betrag ändert sich
    s.text(P(-0.2, 1.2), r"(a)", anker="e")
    s.pfeil(P(0, 0.4), P(1.8, 0.4), farbe=GESCHW, label=r"$\vec v_1$",
            wo="mitte", z=6)
    s.pfeil(P(0, -0.45), P(3.0, -0.45), farbe=GESCHW, label=r"$\vec v_2$",
            wo="mitte", z=6)
    s.hilfslinie([P(1.8, 0.4), P(1.8, -1.25)])
    s.hilfslinie([P(3.0, -0.45), P(3.0, -1.25)])
    s.pfeil(P(1.8, -1.25), P(3.0, -1.25), farbe=BESCHL,
            label=r"$\Delta\vec v\parallel\vec v$", wo="mitte-r", abstand=0.16, z=6)
    # (b) nur die Richtung ändert sich
    O = P(5.4, -0.1)
    s.text(O + P(-0.2, 1.3), r"(b)", anker="e")
    A = O + 2.7 * geo.richtung(18)
    B = O + 2.7 * geo.richtung(-18)
    s.pfeil(O, A, farbe=GESCHW, label=r"$\vec v_1$", wo="mitte", z=6)
    s.pfeil(O, B, farbe=GESCHW, label=r"$\vec v_2$", wo="mitte-r", z=6)
    s.pfeil(A, B, farbe=BESCHL, label=r"$\Delta\vec v\perp\vec v$",
            wo="mitte", abstand=0.15, z=6)
    s.punkt(O, z=8)
    return s


@abbildung("schiefer-wurf")
def schiefer_wurf():
    s = Skizze("schiefer-wurf")
    k = 0.95
    y0, b, c = 0.7, 0.4663, 0.0597
    f = lambda x: y0 + b * x - c * x * x                 # noqa: E731
    df = lambda x: b - 2 * c * x                         # noqa: E731
    xg = b / (2 * c)
    xl = (b + np.sqrt(b * b + 4 * c * y0)) / (2 * c)
    g = Graph(s, 0, k, k)
    g.achsen(-0.3, 10.4, -0.3, 3.2, r"$x$", r"$y$")
    x = np.linspace(0, xl, 300)
    g.kurve(x, f(x), farbe=BAHN, lw=LW_BAHN, z=3)
    s.hilfslinie([g(0, y0), g(1.9, y0)])
    s.winkelbogen(g(0, y0), 0, np.degrees(np.arctan(b)), r=1.0,
                  label=r"$\alpha$")
    s.text(g(-0.12, y0), r"$y_0$", anker="w")
    vx = 2.0
    hell = mische(GESCHW, (1, 1, 1), 0.45)
    for xx in (0.0, xg, 7.2):
        p = g(xx, f(xx))
        vy = vx * df(xx)
        if abs(vy) > 1e-6:
            s.pfeil(p, p + P(vx, 0) * k, farbe=hell, lw=0.7, klein=True, z=5)
            s.pfeil(p, p + P(0, vy) * k, farbe=hell, lw=0.7, klein=True, z=5)
            s.hilfslinie([p + P(vx, 0) * k, p + P(vx, vy) * k],
                         farbe=hell)
        s.pfeil(p, p + P(vx, vy) * k, farbe=GESCHW, z=6)
        s.punkt(p, z=8)
    s.text(g(0, y0) + P(vx, df(0) * vx) * k + P(0.05, 0.1), r"$\vec v_0$",
           anker="n", farbe=GESCHW)
    p3 = g(7.2, f(7.2))
    s.text(p3 + P(vx * k / 2, 0.12), r"$v_x = \mathrm{const}$", anker="n",
           farbe=mische(GESCHW, (0, 0, 0), 0.25))
    s.text(p3 + P(-0.1, vx * df(7.2) * k / 2), r"$v_y$", anker="w",
           farbe=mische(GESCHW, (0, 0, 0), 0.25))
    s.hilfslinie([g(xg, 0), g(xg, f(xg))])
    s.text(g(xg, -0.15), r"$x(t_\tx{max})$", anker="s")
    s.punkt(g(xl, 0), z=8)
    s.text(g(xl, -0.15), r"$x(t_\tx{L})$", anker="s")
    a = g(5.6, 3.0)
    s.pfeil(a, a + P(0, -0.8), farbe=BESCHL, label=r"$\vec g$", wo="mitte",
            z=6)
    return s


@abbildung("polar")
def polar():
    s = Skizze("polar")
    R = 3.1
    g = Graph(s, 0, 1, 1)
    g.achsen(-0.5, 4.1, -0.5, 3.9, r"$x$", r"$y$")
    s.hilfslinie(geo.kreis(P(0, 0), R, 0, 95, 80))
    Pp = R * geo.richtung(40)
    Q = R * geo.richtung(68)
    s.pfeil(P(0, 0), Pp, farbe=ORT, label=r"$\vec r$", wo="mitte", z=5)
    for q, w, L in ((Pp, 40, 0.95), (Q, 68, 0.7)):
        s.pfeil(q, q + L * geo.richtung(w), farbe=mische(ORT, (0, 0, 0), 0.2),
                label=r"$\uv r$", z=6)
        s.pfeil(q, q + L * geo.richtung(w + 90), farbe=GESCHW,
                label=r"$\uv\varphi$", wo="mitte-r", z=6)
        s.punkt(q, z=8)
    s.winkelbogen(P(0, 0), 0, 40, r=0.85, label=r"$\varphi$", label_r=1.15)
    s.text(P(R, -0.12), r"$R$", anker="s")
    o = P(3.6, -1.3)
    s.pfeil(o, o + P(0.6, 0), farbe=TEXT, lw=0.7, klein=True,
            label=r"$\uv x$", z=5)
    s.pfeil(o, o + P(0, 0.6), farbe=TEXT, lw=0.7, klein=True,
            label=r"$\uv y$", z=5)
    return s


@abbildung("kreis-beschleunigt")
def kreis_beschleunigt():
    s = Skizze("kreis-beschleunigt")
    R, w = 3.45, 42
    g = Graph(s, 0, 1, 1)
    g.achsen(-0.45, 4.4, -0.45, 4.2, r"$x$", r"$y$")
    s.hilfslinie(geo.kreis(P(0, 0), R, 0, 100, 80))
    Pp = R * geo.richtung(w)
    er, et = geo.richtung(w), geo.richtung(w + 90)
    s.pfeil(P(0, 0), Pp, farbe=ORT, label=r"$\vec r$", wo="mitte-r", z=5)
    s.pfeil(Pp, Pp + 1.5 * et, farbe=GESCHW, label=r"$\vec v$", z=6)
    A1, A2 = Pp - 1.15 * er, Pp + 0.7 * et
    A = A1 + 0.7 * et
    hell = mische(BESCHL, (1, 1, 1), 0.35)
    s.hilfslinie([A1, A], farbe=hell)
    s.hilfslinie([A2, A], farbe=hell)
    s.pfeil(Pp, A1, farbe=hell, label=r"$\vec a_\perp$", wo="mitte",
            z=6)
    s.pfeil(Pp, A2, farbe=hell, label=r"$\vec a_\parallel$", wo="mitte-r",
            z=6)
    s.pfeil(Pp, A, farbe=BESCHL, lw=1.4, label=r"$\vec a$", z=7)
    s.punkt(Pp, z=8)
    s.winkelbogen(P(0, 0), 0, w, r=0.75, label=r"$\varphi$", label_r=1.05)
    return s


@abbildung("kruemmungskreis")
def kruemmungskreis():
    s = Skizze("kruemmungskreis")
    k = 1.1
    x = np.linspace(-0.8, 4.8, 200)
    s.linie(np.column_stack([x, 0.25 * (x - 2) ** 2 + 0.3]) * k, farbe=BAHN,
            lw=LW_BAHN, z=3)
    s.text(P(4.8, 0.25 * 2.8 ** 2 + 0.3) * k + P(0.1, 0), r"$\Gamma$",
           anker="e")
    Pp, M = P(2, 0.3) * k, P(2, 2.3) * k
    rho = 2 * k   # Krümmungsradius des Scheitels: 1/(2*0.25)
    s.linie(geo.kreis(M, rho), farbe=mische(DREH_(), (1, 1, 1), 0.2),
            lw=0.6, strich=(0, (3.2, 2.2)), z=2)
    q = M + rho * geo.richtung(-150)
    s.linie([M, q], farbe=TEXT, lw=0.7, z=4)
    mid = (M + q) / 2
    s.text(mid + 0.12 * geo.normal(q - M) * -1, r"$\varrho$", anker="nw")
    s.punkt(M, z=8)
    s.text(M + P(0, 0.12), r"Krümmungszentrum", anker="n")
    s.pfeil(Pp, Pp + P(1.5, 0), farbe=GESCHW, label=r"$\vec v$", z=6)
    s.pfeil(Pp, Pp + P(0, 1.1), farbe=BESCHL, label=r"$\vec a_\perp$",
            wo="mitte-r", z=6)
    s.punkt(Pp, z=8)
    return s


def DREH_():
    from abb.stil import DREH
    return DREH


@abbildung("hammerwurf")
def hammerwurf():
    s = Skizze("hammerwurf")
    R = 2.8
    O = P(0, 0)
    s.linie(geo.kreis(O, R), farbe=HILF, lw=0.7, strich=(0, (4, 2.5)), z=2)
    s.punkt(O, z=8)
    s.text(O + P(0.1, -0.1), r"$O$", anker="se")
    Pp = R * geo.richtung(60)
    Ar = Pp + 1.7 * geo.richtung(240)
    At = Pp + 0.75 * geo.richtung(150)
    A = Ar + At - Pp
    H = Pp + 1.6 * (A - Pp)
    s.hilfslinie([O, Pp])
    s.linie([A, H], farbe=HILF, lw=0.9, z=3)
    s.punkt(H, farbe=HILF, r=0.06)
    s.text(H + P(-0.12, 0), r"Hände", anker="w", farbe=HILF)
    hell = mische(BESCHL, (1, 1, 1), 0.35)
    s.pfeil(Pp, Ar, farbe=hell, label=r"$\vec a_\perp$", wo="mitte",
            abstand=0.12, z=6)
    # Dreieck: a_parallel an die Spitze von a_perp gesetzt (a = a_perp + a_par)
    s.pfeil(Ar, A, farbe=hell, label=r"$\vec a_\parallel$", wo="mitte",
            abstand=0.1, z=6)
    ba = s.pfeil(Pp, A, farbe=BESCHL, lw=1.5, z=7)
    # Beschriftung unter der Spitze, zwischen Seil und gestrichelter Linie
    s.text(A + 0.28 * geo.richtung(115), r"$\vec a$", anker="c",
           farbe=BESCHL, besitzer=ba)
    s.pfeil(Pp, Pp + 1.6 * geo.richtung(150), farbe=GESCHW,
            label=r"$\vec v$", z=6)
    s.punkt(Pp, farbe=KONTUR, r=0.13, z=8)
    s.text(Pp + P(0.22, 0), r"Hammer", anker="e")
    w_seil = geo.winkel(A - Pp)
    s.winkelbogen(Pp, 240, w_seil, r=0.95, label=r"$\theta$")
    return s


@abbildung("omega-vektor")
def omega_vektor():
    from abb.stil import DREH
    s = Skizze("omega-vektor")
    ans = raum.Ansicht(el=22)
    R = 2.4
    bahn = ans.kreis(0, R, 0, 360, 200)
    s.verlauf(bahn, c1=mische(KOERPER_HELL, (1, 1, 1), 0.5), c2=KOERPER_HELL,
              richtung=(1, -1), kontur=None, z=1)
    s.linie(bahn, farbe=BAHN, lw=LW_BAHN, z=3)
    o = ans.p(0, 0, 0)
    s.hilfslinie([ans.p(0, 0, -1.2), o])
    s.pfeil(o, ans.p(0, 0, 2.6), farbe=DREH, lw=1.5, label=r"$\vec\omega$",
            z=6)
    t = np.radians(-55)
    Pp = ans.p(R * np.cos(t), R * np.sin(t), 0)
    s.pfeil(o, Pp, farbe=ORT, label=r"$\vec r$", wo="mitte-r", z=5)
    v3 = np.array([-np.sin(t), np.cos(t), 0]) * 1.5
    s.pfeil(Pp, ans.p(*(np.array([R * np.cos(t), R * np.sin(t), 0]) + v3)),
            farbe=GESCHW, label=r"$\vec v = \vec\omega\times\vec r$", z=6)
    s.punkt(Pp, z=8)
    s.punkt(o, z=8)
    m = ans.p(0, 0, 1.75)
    s.drehpfeil(m, 0.5, -70, 215, ry=0.5 * np.sin(ans.el), farbe=DREH,
                lw=0.9, z=6)
    return s


@abbildung("vektor-drehung")
def vektor_drehung():
    from abb.stil import DREH
    s = Skizze("vektor-drehung")
    ans = raum.Ansicht(el=22)
    h, rho = 2.8, 2.2
    pa, qa = np.radians(-28), np.radians(12)
    P3 = np.array([rho * np.cos(pa), rho * np.sin(pa), h])
    Q3 = np.array([rho * np.cos(qa), rho * np.sin(qa), h])
    O, C = ans.p(0, 0, 0), ans.p(0, 0, h)
    Pp, Q = ans.p(*P3), ans.p(*Q3)
    s.hilfslinie(ans.kreis(h, rho, 0, 360, 160))
    s.pfeil(O, ans.p(0, 0, h + 1.3), farbe=DREH, lw=1.3,
            label=r"$\vec\omega$", z=6)
    hell = mische(ORT, (1, 1, 1), 0.6)
    s.linie([C, Q], farbe=hell, lw=0.7, z=3)
    s.pfeil(O, Q, farbe=hell, z=4)
    s.linie([C, Pp], farbe=mische(ORT, (1, 1, 1), 0.15), lw=0.9, z=3)
    s.text(C + 0.55 * (Pp - C) + P(0, -0.1), r"$A_\perp$", anker="s",
           farbe=ORT)
    s.pfeil(O, Pp, farbe=ORT, z=6)
    s.text(O + 0.5 * (Pp - O) + P(0.12, -0.05), r"$\vec A$", anker="e",
           farbe=ORT)
    s.pfeil(Pp, Q, farbe=BESCHL, lw=1.2, label=r"$\dd\vec A$",
            wo="mitte-r", abstand=0.16, z=7)
    ws = np.linspace(pa, qa, 40)
    bog = np.array([ans.p(0.75 * np.cos(w), 0.75 * np.sin(w), h) for w in ws])
    bes = object()
    s.linie(bog, farbe=TEXT, lw=0.5, z=4, besitzer=bes)
    wm = (pa + qa) / 2
    pm = ans.p(0.75 * np.cos(wm), 0.75 * np.sin(wm), h)
    ziel = C + P(-0.3, 0.65)
    s.linie([pm, ziel], farbe=HILF, lw=0.45, z=4, besitzer=bes)
    s.text(ziel + P(-0.03, 0), r"$\dd\varphi$", anker="nw", besitzer=bes)
    e_a = P3 / np.linalg.norm(P3)
    ez = np.array([0, 0, 1.0])
    th = np.arccos(e_a @ ez)
    u = (e_a - np.cos(th) * ez)
    u /= np.linalg.norm(u)
    bog = np.array([ans.p(*(0.95 * (np.cos(a) * ez + np.sin(a) * u)))
                    for a in np.linspace(0, th, 40)])
    s.linie(bog, farbe=TEXT, lw=0.5, z=4)
    mm = 1.25 * (np.cos(th / 2) * ez + np.sin(th / 2) * u)
    s.text(ans.p(*mm), r"$\theta$", anker="c")
    s.punkt(O, z=8)
    s.text(O + P(0, -0.12), r"$O$", anker="s")
    s.punkt(C, r=0.03, z=8)
    return s
