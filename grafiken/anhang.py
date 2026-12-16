"""Abbildungen Anhang A (Mathematische Hilfsmittel)."""
import numpy as np

from abb import Graph, Skizze, abbildung, geo, raum
from abb.koerper import kugel
from abb.stil import (BESCHL, DREH, GESCHW, HILF, KONTUR, KOERPER,  # noqa
                      KRAFT, LW_ACHSE, LW_KURVE, LW_MASS, ORT, TEXT, mische)
from kap2 import achsen3d

P = geo.P
ORT_HELL = mische(ORT, (1, 1, 1), 0.45)
FELD = mische(ORT, (1, 1, 1), 0.35)
KURVE = mische(TEXT, (1, 1, 1), 0.2)


def _achsen2d(s, o, lx, ly, xl=r"$x$", yl=r"$y$", farbe=TEXT):
    s.pfeil(o, o + P(lx, 0), farbe=farbe, lw=LW_ACHSE, klein=True, label=xl,
            z=4)
    s.pfeil(o, o + P(0, ly), farbe=farbe, lw=LW_ACHSE, klein=True, label=yl,
            z=4)


# ----------------------------------------------------------------------
@abbildung("vektor-addition")
def vektor_addition():
    s = Skizze("vektor-addition")
    k = 0.75
    # (a) Addition
    O = P(0, 0)
    a1, a2 = P(3, 1) * k, P(1, 3) * k
    s.pfeil(O, a1, farbe=ORT, label=r"$\vec a_1$", wo="mitte-r", z=6)
    s.pfeil(O, a2, farbe=ORT, label=r"$\vec a_2$", wo="mitte", z=6)
    s.pfeil(a1, a1 + a2, farbe=ORT_HELL, strich=(0, (4, 2)), z=5,
            label=r"$\vec a_2$", wo="mitte-r")
    s.pfeil(a2, a1 + a2, farbe=ORT_HELL, strich=(0, (4, 2)), z=5,
            label=r"$\vec a_1$", wo="mitte")
    s.pfeil(O, a1 + a2, farbe=DREH, lw=1.4, label=r"$\vec a_1 + \vec a_2$",
            wo="ende", z=7)
    s.punkt(O)
    s.text(P(1.5, -0.75), r"(a) Addition", anker="s")
    # (b) Subtraktion
    o = P(5.6, 0)
    b1, b2 = P(2, 4) * 0.62, P(4, 2) * 0.62
    s.pfeil(o, o + b1, farbe=ORT, label=r"$\vec a_1$", wo="mitte", z=6)
    s.pfeil(o, o + b2, farbe=ORT, label=r"$\vec a_2$", wo="mitte-r", z=6)
    s.pfeil(o + b2, o + b1, farbe=DREH, lw=1.4,
            label=r"$\vec a_1 - \vec a_2$", wo="mitte-r", abstand=0.12, z=7)
    s.punkt(o)
    s.text(o + P(1.25, -0.75), r"(b) Subtraktion", anker="s")
    return s


# ----------------------------------------------------------------------
@abbildung("vektor-produkte")
def vektor_produkte():
    s = Skizze("vektor-produkte")
    # (a) Projektion
    O = P(0, 0)
    th = 38
    a = 2.6 * geo.richtung(th)
    fuss = P(a[0], 0)
    s.linie([P(-0.3, 0), P(3.4, 0)], farbe=HILF, lw=0.6, z=2)
    s.linie([O, fuss], farbe=mische(ORT, (1, 1, 1), 0.6), lw=4.0, z=3,
            kappe="butt")
    s.pfeil(O, P(1.0, 0), farbe=TEXT, lw=1.1, z=6)
    s.text(P(0.5, -0.1), r"$\uv e$", anker="s")
    s.pfeil(O, a, farbe=ORT, label=r"$\vec a$", wo="mitte", z=6)
    s.hilfslinie([a, fuss])
    s.rechter_winkel(fuss, P(-1, 0), P(0, 1), s=0.18)
    s.winkelbogen(O, 0, th, r=1.15, label=r"$\theta$")
    s.text(P(a[0] / 2 + 0.95, -0.12), r"$\vec a\cdot\uv e = a\cos\theta$",
           anker="s", farbe=ORT)
    s.punkt(O)
    s.text(P(1.4, -0.95), r"(a) Skalarprodukt", anker="s")
    # (b) Kreuzprodukt
    ans = raum.Ansicht(el=38, ursprung=(5.0, -0.2))
    th2 = 55
    A3 = np.array([2.4, 0, 0])
    B3 = 1.8 * np.array([np.cos(np.radians(th2)), np.sin(np.radians(th2)),
                         0])
    o = ans.p(0, 0, 0)
    flaeche = [o, ans.p(*A3), ans.p(*(A3 + B3)), ans.p(*B3)]
    s.flaeche(flaeche, farbe=mische(DREH, (1, 1, 1), 0.85), kontur=None,
              z=1)
    s.linie([ans.p(*A3), ans.p(*(A3 + B3)), ans.p(*B3)], farbe=HILF,
            lw=0.6, strich=(0, (3, 2)), z=2)
    s.pfeil(o, ans.p(*A3), farbe=ORT, label=r"$\vec a$", wo="mitte-r", z=6)
    s.pfeil(o, ans.p(*B3), farbe=ORT, label=r"$\vec b$", wo="mitte", z=6)
    bog = [ans.p(0.7 * np.cos(t), 0.7 * np.sin(t), 0)
           for t in np.radians(np.linspace(0, th2, 30))]
    s.linie(bog, farbe=TEXT, lw=LW_MASS, z=4)
    s.text(ans.p(0.95 * np.cos(np.radians(th2 / 2)),
                 0.95 * np.sin(np.radians(th2 / 2)), 0), r"$\theta$",
           anker="c")
    s.pfeil(o, ans.p(0, 0, 2.0), farbe=DREH, lw=1.4,
            label=r"$\vec a\times\vec b$", z=7)
    s.text(ans.p(*(0.55 * (A3 + B3))) + P(0.25, 0.0), r"$ab\sin\theta$",
           anker="c", farbe=DREH)
    s.punkt(o)
    s.text(o + P(1.55, -0.75), r"(b) Kreuzprodukt", anker="s")
    return s


# ----------------------------------------------------------------------
@abbildung("ableitung-tangente")
def ableitung_tangente():
    s = Skizze("ableitung-tangente")
    g = Graph(s, 0, 1.0, 1.0)

    def f(x):
        return 0.22 * x ** 2 + 0.45

    g.achsen(0, 5.0, 0, 4.4, r"$x$", r"$y$")
    x = np.linspace(0.2, 4.15, 200)
    g.kurve(x, f(x), farbe=ORT, lw=LW_KURVE, z=4)
    s.text(g(4.15, f(4.15)) + P(0.1, 0), r"$f(x)$", anker="e", farbe=ORT)
    x0, dx = 1.5, 1.9
    x1 = x0 + dx
    m_s = (f(x1) - f(x0)) / dx
    m_t = 0.44 * x0
    # Sekante und Tangente
    xs = np.array([0.75, 3.9])
    g.kurve(xs, f(x0) + m_s * (xs - x0), farbe=DREH, lw=1.0, z=3)
    s.text(g(3.9, f(x0) + m_s * (3.9 - x0)) + P(0.15, -0.2), r"Sekante",
           anker="e", farbe=DREH)
    xt = np.array([0.1, 4.4])
    g.kurve(xt, f(x0) + m_t * (xt - x0), farbe=KRAFT, lw=1.0,
            strich=(0, (5, 2.5)), z=3)
    s.text(g(4.4, f(x0) + m_t * (4.4 - x0)) + P(0.08, 0),
           r"Tangente, Steigung $f'(x_0)$", anker="e", farbe=KRAFT)
    # Steigungsdreieck
    s.linie([g(x0, f(x0)), g(x1, f(x0)), g(x1, f(x1))], farbe=TEXT,
            lw=0.7, z=4)
    s.text(g(x0 + dx / 2, f(x0)) + P(0, -0.08), r"$\Delta x$", anker="s")
    s.text(g(x1, (f(x0) + f(x1)) / 2) + P(0.1, 0), r"$\Delta y$", anker="e")
    for xx, lab in ((x0, r"$x_0$"), (x1, r"$x_0 + \Delta x$")):
        s.hilfslinie([g(xx, 0), g(xx, f(xx))])
        s.text(g(xx, 0) + P(0, -0.1), lab, anker="s")
        s.punkt(g(xx, f(xx)), z=8)
    return s


# ----------------------------------------------------------------------
@abbildung("riemann-summe")
def riemann_summe():
    s = Skizze("riemann-summe")
    g = Graph(s, 0, 1.15, 1.0)

    def f(x):
        return 1.7 + 0.8 * np.sin(0.95 * x - 0.6) + 0.12 * x

    g.achsen(0, 5.6, 0, 3.4, r"$x$", r"$y$")
    a, b, n = 0.6, 4.8, 7
    dx = (b - a) / n
    k_hell = 3
    for k in range(n):
        xk = a + k * dx
        ecken = [g(xk, 0), g(xk + dx, 0), g(xk + dx, f(xk)), g(xk, f(xk))]
        hell = k == k_hell
        s.flaeche(ecken, farbe=mische(ORT, (1, 1, 1),
                                      0.55 if hell else 0.85),
                  kontur=mische(ORT, (1, 1, 1), 0.3), lw=0.5, z=2)
    x = np.linspace(0.2, 5.2, 200)
    g.kurve(x, f(x), farbe=ORT, lw=LW_KURVE, z=4)
    s.text(g(5.2, f(5.2)) + P(0.08, 0), r"$f(x)$", anker="e", farbe=ORT)
    xk = a + k_hell * dx
    s.text(g(xk + dx / 2, f(xk) / 2), r"$\Delta A_k$", anker="c", groesse=9)
    s.punkt(g(xk, f(xk)), z=8)
    s.text(g(xk, f(xk)) + P(-0.06, 0.1), r"$f(x_k)$", anker="nw")
    s.mass(g(xk, -0.62), g(xk + dx, -0.62), None, hilfslinien=False)
    for xx in (xk, xk + dx):
        s.hilfslinie([g(xx, -0.45), g(xx, -0.72)])
    s.text(g(xk + dx / 2, -0.72), r"$\Delta x$", anker="s")
    for xx, lab in ((a, r"$a$"), (b, r"$b$")):
        s.text(g(xx, 0) + P(0, -0.1), lab, anker="s")
    s.text(g(xk, 0) + P(0, -0.1), r"$x_k$", anker="s")
    return s


# ----------------------------------------------------------------------
@abbildung("koordinaten-drehung")
def koordinaten_drehung():
    s = Skizze("koordinaten-drehung")
    O = P(0, 0)
    ph = 28
    _achsen2d(s, O, 3.6, 3.0)
    ex, ey = geo.richtung(ph), geo.richtung(ph + 90)
    s.pfeil(O, 3.4 * ex, farbe=DREH, lw=LW_ACHSE, klein=True, label=r"$x'$",
            z=4)
    s.pfeil(O, 2.9 * ey, farbe=DREH, lw=LW_ACHSE, klein=True, label=r"$y'$",
            z=4)
    s.winkelbogen(O, 0, ph, r=1.25, label=r"$\varphi$", farbe=DREH)
    Pp = P(2.0, 2.2)
    s.pfeil(O, Pp, farbe=ORT, label=r"$\vec r$", wo="mitte-r", abstand=0.1,
            z=6)
    s.punkt(Pp, z=8)
    s.text(Pp + P(0.08, 0.08), r"$P$", anker="ne")
    # Koordinaten in S (grau) und S' (violett)
    s.hilfslinie([Pp, P(Pp[0], 0)])
    s.hilfslinie([Pp, P(0, Pp[1])])
    s.text(P(Pp[0], -0.1), r"$x_P$", anker="s")
    s.text(P(-0.1, Pp[1]), r"$y_P$", anker="w")
    fx = (Pp @ ex) * ex
    fy = (Pp @ ey) * ey
    s.hilfslinie([Pp, fx], farbe=mische(DREH, (1, 1, 1), 0.3))
    s.hilfslinie([Pp, fy], farbe=mische(DREH, (1, 1, 1), 0.3))
    s.text(fx + 0.12 * geo.richtung(ph - 90), r"$x_P'$", anker="se",
           farbe=DREH)
    s.text(fy + 0.12 * geo.richtung(ph + 180), r"$y_P'$", anker="w",
           farbe=DREH)
    s.punkt(O)
    s.text(P(-0.08, -0.08), r"$O$", anker="sw")
    return s


# ----------------------------------------------------------------------
@abbildung("kugelkoordinaten")
def kugelkoordinaten():
    s = Skizze("kugelkoordinaten")
    ans = raum.Ansicht(el=20, az=122)
    achsen3d(s, ans, 3.6, 4.4, 4.2)
    r, th, ph = 3.6, np.radians(50), np.radians(58)
    R3 = r * np.array([np.cos(ph) * np.sin(th), np.sin(ph) * np.sin(th),
                       np.cos(th)])
    Q3 = np.array([R3[0], R3[1], 0])
    o, Pp, Q = ans.p(0, 0, 0), ans.p(*R3), ans.p(*Q3)
    s.hilfslinie([Pp, Q])
    s.hilfslinie([o, Q])
    s.pfeil(o, Pp, farbe=ORT, lw=1.3, label=r"$r$", wo="mitte-r",
            abstand=0.1, z=6)
    s.punkt(Pp, z=8)
    s.text(Pp + P(-0.12, 0.1), r"$P$", anker="nw")
    # Winkel theta (von der z-Achse zu r) und phi (von x zur Projektion)
    rho = 1.5
    bt = [ans.p(*(rho * np.array([np.cos(ph) * np.sin(a),
                                  np.sin(ph) * np.sin(a), np.cos(a)])))
          for a in np.linspace(0, th, 40)]
    s.linie(bt, farbe=TEXT, lw=LW_MASS, z=5)
    am = th / 2
    s.text(ans.p(*(1.8 * np.array([np.cos(ph) * np.sin(am),
                                    np.sin(ph) * np.sin(am), np.cos(am)]))),
           r"$\vartheta$", anker="c")
    bp = [ans.p(1.5 * np.cos(a), 1.5 * np.sin(a), 0)
          for a in np.linspace(0, ph, 40)]
    s.linie(bp, farbe=TEXT, lw=LW_MASS, z=5)
    s.text(ans.p(1.85 * np.cos(ph / 2), 1.85 * np.sin(ph / 2), 0),
           r"$\varphi$", anker="c")
    # Basisvektoren in P
    L = 0.9
    er = R3 / r
    et = np.array([np.cos(ph) * np.cos(th), np.sin(ph) * np.cos(th),
                   -np.sin(th)])
    ep = np.array([-np.sin(ph), np.cos(ph), 0])
    for e, lab in ((er, r"$\uv r$"), (et, r"$\uv\vartheta$"),
                   (ep, r"$\uv\varphi$")):
        s.pfeil(Pp, ans.p(*(R3 + L * e)), farbe=DREH, lw=0.9, klein=True,
                label=lab, z=7)
    return s


# ----------------------------------------------------------------------
def _feld(s, o, v, h=1.05, n=5, laenge=0.42, farbe=FELD, skal=None):
    """Vektorfeld v(x, y) auf einem n x n-Gitter um o (Halbbreite h)."""
    xs = np.linspace(-h, h, n)
    vals = [(x, y, np.asarray(v(x, y), float)) for x in xs for y in xs]
    vmax = max(np.hypot(*w) for _, _, w in vals) if skal is None else skal
    for x, y, w in vals:
        b = np.hypot(*w)
        if b < 1e-9 or (abs(x) < 1e-9 and abs(y) < 1e-9):
            continue
        d = laenge * w / vmax
        p = o + P(x, y) - d / 2
        s.pfeil(p, p + d, farbe=farbe, lw=0.8, klein=True, z=3)


@abbildung("divergenz-rotation")
def divergenz_rotation():
    s = Skizze("divergenz-rotation")
    felder_div = [
        (lambda x, y: (0.8, 0.5), r"$\vec\nabla\cdot\vec v_1 = 0$"),
        (lambda x, y: (x, y), r"$\vec\nabla\cdot\vec v_2 > 0$"),
        (lambda x, y: (-x, -y), r"$\vec\nabla\cdot\vec v_3 < 0$"),
    ]
    felder_rot = [
        (lambda x, y: (-y, x), r"$(\vec\nabla\times\vec v_4)_z > 0$", 1),
        (lambda x, y: (y, -x), r"$(\vec\nabla\times\vec v_5)_z < 0$", -1),
        (lambda x, y: (0.8, 0.5), r"$\vec\nabla\times\vec v_6 = \vec 0$", 0),
    ]
    dx, dy = 3.4, -3.5
    for i, (v, lab) in enumerate(felder_div):
        o = P(i * dx, 0)
        _feld(s, o, v)
        q = 0.32
        s.flaeche([o + P(-q, -q), o + P(q, -q), o + P(q, q), o + P(-q, q)],
                  farbe=mische(BESCHL, (1, 1, 1), 0.85),
                  kontur=BESCHL, lw=0.6, z=2)
        s.punkt(o, farbe=BESCHL, z=8)
        s.text(o + P(0, -1.45), lab, anker="s")
    for i, (v, lab, sinn) in enumerate(felder_rot):
        o = P(i * dx, dy)
        _feld(s, o, v)
        rr = 0.3
        s.flaeche(geo.kreis(o, rr, n=40), farbe=(1, 1, 1), kontur=BESCHL,
                  lw=0.7, z=4)
        for w in (0, 90, 180, 270):
            s.linie([o, o + rr * geo.richtung(w + 20)], farbe=BESCHL, lw=0.7,
                    z=5)
        if sinn:
            a0, a1 = (200, 340) if sinn > 0 else (340, 200)
            s.drehpfeil(o, 0.5, a0, a1, farbe=DREH, lw=0.9, z=6)
        s.punkt(o, farbe=BESCHL, z=8)
        s.text(o + P(0, -1.45), lab, anker="s")
    return s


# ----------------------------------------------------------------------
@abbildung("wegintegral")
def wegintegral():
    s = Skizze("wegintegral")

    def v(x, y):
        return (0.6 + 0.25 * y, 0.5 - 0.3 * x + 0.1 * y)

    A, B = P(0.6, 0.7), P(5.0, 2.7)
    kurve = geo.bezier(A, P(2.0, 3.4), P(3.2, -0.6), B, 300)
    Q, t = geo.bogenpunkt(kurve, 0.2)
    t = geo.einheit(t)
    w = np.array(v(*Q))
    Ts = Q + 0.95 * t
    Tv = Q + 1.15 * w / np.hypot(*w)
    # Bereiche der Beschriftungen (x0, y0, x1, y1), dort keine Feldpfeile
    frei = [(Ts[0] - 1.25, Ts[1] + 0.0, Ts[0] + 1.05, Ts[1] + 0.55),
            (Tv[0] + 0.0, Tv[1] - 0.3, Tv[0] + 1.85, Tv[1] + 0.3),
            (A[0] - 0.6, A[1] - 0.7, A[0] + 0.6, A[1] - 0.05),
            (B[0] - 0.1, B[1] - 0.3, B[0] + 0.9, B[1] + 0.3)]
    for x in np.arange(0.3, 5.6, 0.75):
        for y in np.arange(0.3, 3.4, 0.75):
            if any(x0 - 0.2 < x < x1 + 0.2 and y0 - 0.15 < y < y1 + 0.15
                   for x0, y0, x1, y1 in frei):
                continue
            ww = np.array(v(x, y))
            d = 0.45 * ww / 1.3
            p = P(x, y) - d / 2
            s.pfeil(p, p + d, farbe=mische(FELD, (1, 1, 1), 0.35), lw=0.7,
                    klein=True, z=2)
    s.linie(kurve, farbe=KURVE, lw=1.4, z=4)
    s.punkt(A, z=8)
    s.punkt(B, z=8)
    s.text(A + P(0.0, -0.12), r"$\vec\gamma(a)$", anker="s")
    s.text(B + P(0.1, 0.0), r"$\vec\gamma(b)$", anker="e")
    s.text(kurve[25] + P(-0.12, 0.0), r"$\gamma$", anker="w")
    s.pfeil(Q, Ts, farbe=ORT, lw=1.3, z=7)
    s.text(Ts + P(-0.1, 0.1),
           r"$\dd\vec s = \dot{\vec\gamma}\,\dd t$", anker="n", farbe=ORT)
    s.pfeil(Q, Tv, farbe=KRAFT, lw=1.3, z=7)
    s.text(Tv + P(0.12, -0.02), r"$\vec v(\vec\gamma(t))$", anker="e",
           farbe=KRAFT)
    s.punkt(Q, z=8)
    return s


# ----------------------------------------------------------------------
@abbildung("kegelschnitt-herleitung")
def kegelschnitt_herleitung():
    s = Skizze("kegelschnitt-herleitung")
    a, b = 3.0, 2.0
    c = np.sqrt(a * a - b * b)
    p, e = b * b / a, c / a
    s.flaeche(geo.ellipse(P(0, 0), a, b), farbe=mische(KOERPER, (1, 1, 1),
                                                       0.6),
              kontur=None, z=0.5)
    s.linie(geo.ellipse(P(0, 0), a, b), farbe=KURVE, lw=1.3, z=3)
    s.linie([P(-3.5, 0), P(3.7, 0)], farbe=HILF, lw=0.6, z=2)
    F, F2 = P(c, 0), P(-c, 0)
    phi = 120
    r = p / (1 + e * np.cos(np.radians(phi)))
    Pp = F + r * geo.richtung(phi)
    L = P(Pp[0], 0)
    s.flaeche([F2, L, Pp], farbe=mische(GESCHW, (1, 1, 1), 0.82), kontur=None,
              z=1)
    s.pfeil(F, Pp, farbe=ORT, lw=1.3, label=r"$r$", wo="mitte-r", z=6)
    s.pfeil(F2, Pp, farbe=ORT_HELL, lw=1.3, label=r"$\tilde r$", wo="mitte",
            z=6)
    s.linie([Pp, L], farbe=GESCHW, lw=1.0, z=5)
    s.text((Pp + L) / 2 + P(-0.08, 0), r"$r\sin\varphi$", anker="w",
           farbe=GESCHW)
    s.linie([F2, L], farbe=GESCHW, lw=1.0, z=5)
    s.text((F2 + L) / 2 + P(0, 0.08), r"$2c + r\cos\varphi$", anker="n",
           farbe=GESCHW)
    s.rechter_winkel(L, P(-1, 0), P(0, 1), s=0.18)
    s.winkelbogen(F, 0, phi, r=0.45, label=r"$\varphi$")
    s.mass(F2 + P(0, -0.45), F + P(0, -0.45), r"$2c$", versatz=0,
           anker="s")
    for q in (F, F2):
        s.hilfslinie([q, q + P(0, -0.6)])
    for q, lab, an, dxy in ((F, r"$F$", "se", P(0.1, -0.08)),
                            (F2, r"$F'$", "sw", P(-0.1, -0.08))):
        s.punkt(q, z=8)
        s.text(q + dxy, lab, anker=an)
    kugel(s, Pp, 0.08, z=8)
    s.text(Pp + P(0.05, 0.12), r"$P$", anker="n")
    return s


# ----------------------------------------------------------------------
@abbildung("gekoppelte-pendel")
def gekoppelte_pendel():
    s = Skizze("gekoppelte-pendel")
    d, l = 2.6, 3.0
    s.boden(P(-0.8, 0), P(d + 0.8, 0), seite=1)
    enden = []
    for x0, ph, lab in ((0, 16, r"$\varphi_1$"), (d, 8, r"$\varphi_2$")):
        A = P(x0, 0)
        B = A + l * geo.richtung(-90 + ph)
        s.hilfslinie([A, A + P(0, -l - 0.3)])
        s.linie([A, B], farbe=KONTUR, lw=0.9, z=3)
        rb = 1.55
        s.winkelbogen(A, -90, -90 + ph, r=rb)
        s.text(A + rb * geo.richtung(-90 + ph) + P(0.1, 0.05), lab, anker="e")
        s.punkt(A, z=8)
        enden.append(B)
    s.feder(enden[0], enden[1], windungen=7, breite=0.22)
    for B in enden:
        kugel(s, B, 0.17, farbe=mische(TEXT, (1, 1, 1), 0.35), z=6)
    s.text(enden[0] + P(-0.25, -0.05), r"$m$", anker="w")
    s.text(enden[1] + P(0.25, -0.05), r"$m$", anker="e")
    s.text((enden[0] + enden[1]) / 2 + P(0, -0.3), r"$D$", anker="s")
    s.text(P(0, 0) + 0.28 * (enden[0] - P(0, 0)) + P(-0.12, 0), r"$l$",
           anker="w")
    return s


# ----------------------------------------------------------------------
@abbildung("torus")
def torus():
    s = Skizze("torus")
    R, r = 2.2, 1.0
    hell = mische(KOERPER, (1, 1, 1), 0.45)
    # (a) Querschnitt des Torus
    s.linie([P(0, -1.6), P(0, 1.6)], farbe=HILF, lw=0.6, strich=(0, (4, 3)),
            z=2)
    s.pfeil(P(0, 1.6), P(0, 2.0), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$z$", z=4)
    for sg in (-1, 1):
        M = P(sg * R, 0)
        s.flaeche(geo.kreis(M, r, 0, 360, 90), farbe=hell, kontur=KONTUR,
                  z=1)
        s.punkt(M, r=0.035, z=8)
    M = P(R, 0)
    th = 52
    chi = 0.8
    Q = M + chi * geo.richtung(th)
    s.linie([M, M + P(r + 0.25, 0)], farbe=HILF, lw=0.5, z=3)
    s.linie([M, Q], farbe=ORT, lw=1.0, z=5)
    s.punkt(Q, farbe=ORT, r=0.04, z=8)
    s.text((M + Q) / 2 + P(-0.08, 0.08), r"$\chi$", anker="nw", farbe=ORT)
    s.winkelbogen(M, 0, th, r=0.36, label=r"$\vartheta$", label_r=0.62)
    ML = P(-R, 0)
    s.linie([ML, ML + r * geo.richtung(135)], farbe=TEXT, lw=0.7, z=5)
    s.text(ML + 0.55 * r * geo.richtung(135) + P(0.04, 0.06), r"$r$",
           anker="ne")
    s.mass(P(0, -r - 0.35), P(R, -r - 0.35), r"$R$", anker="s")
    s.hilfslinie([M + P(0, -0.04), M + P(0, -r - 0.47)])
    s.text(P(0, -2.3), r"(a) Torus, Querschnitt", anker="s")
    # (b) rechteckiger Querschnitt
    o = P(7.4, 0)
    s.linie([o + P(0, -1.6), o + P(0, 1.6)], farbe=HILF, lw=0.6,
            strich=(0, (4, 3)), z=2)
    s.pfeil(o + P(0, 1.6), o + P(0, 2.0), farbe=TEXT, lw=LW_ACHSE,
            klein=True, label=r"$z$", z=4)
    for sg in (-1, 1):
        x0, x1 = sg * (R - r), sg * (R + r)
        s.flaeche([o + P(x0, -r), o + P(x1, -r), o + P(x1, r), o + P(x0, r)],
                  farbe=hell, kontur=KONTUR, z=1)
    s.mass(o + P(0, -r - 0.35), o + P(R - r, -r - 0.35), r"$R-r$",
           anker="s")
    s.hilfslinie([o + P(R - r, -r - 0.04), o + P(R - r, -r - 0.47)])
    s.mass(o + P(0, r + 0.35), o + P(R + r, r + 0.35), r"$R+r$", anker="n")
    s.hilfslinie([o + P(R + r, r + 0.04), o + P(R + r, r + 0.47)])
    s.mass(o + P(R + r + 0.3, -r), o + P(R + r + 0.3, r), r"$2r$",
           anker="e")
    s.text(o + P(0, -2.3), r"(b) rechteckiger Querschnitt", anker="s")
    return s


@abbildung("federkette")
def federkette():
    """Zwei gleiche Massen zwischen zwei Wänden, verbunden durch drei
    gleiche Federn; Auslenkungen x_1, x_2 aus der Ruhelage."""
    from abb.koerper import klotz
    s = Skizze("federkette")
    L, b, h = 9.0, 1.0, 0.8
    # Wände
    for x, seite in ((0.0, 1), (L, -1)):
        s.boden(P(x, -0.1), P(x, h + 0.7), seite=seite)
    s.boden(P(0, 0), P(L, 0), seite=-1)
    m1, m2 = 3.0, 6.0
    for xm in (m1, m2):
        klotz(s, P(xm, 0), b, h)
    yf = h / 2
    s.feder(P(0, yf), P(m1 - b / 2, yf), windungen=7, breite=0.24)
    s.feder(P(m1 + b / 2, yf), P(m2 - b / 2, yf), windungen=7, breite=0.24)
    s.feder(P(m2 + b / 2, yf), P(L, yf), windungen=7, breite=0.24)
    for xm, lab in ((m1, r"$m$"), (m2, r"$m$")):
        s.text(P(xm, h / 2), lab, z=11)
    for xf, lab in ((m1 / 2, r"$D$"), ((m1 + m2) / 2, r"$D$"),
                    ((m2 + L) / 2, r"$D$")):
        s.text(P(xf, yf + 0.35), lab, anker="n")
    # Auslenkungen
    for xm, lab in ((m1, r"$x_1$"), (m2, r"$x_2$")):
        s.hilfslinie([P(xm, h + 0.1), P(xm, h + 1.05)])
        s.pfeil(P(xm, h + 0.85), P(xm + 0.75, h + 0.85), farbe=ORT,
                lw=0.9, klein=True)
        s.text(P(xm + 0.85, h + 0.85), lab, anker="e", farbe=ORT)
    return s
