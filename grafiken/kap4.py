"""Abbildungen Kapitel 4 (Erhaltungssätze)."""
import numpy as np

from abb.skizze import anker_fuer
from abb import Graph, Skizze, abbildung, geo
from abb.figur import silhouette
from abb.koerper import klotz, kugel
from abb.stil import (BESCHL, DREH, ENERGIE, GESCHW, HILF, KONTUR,  # noqa
                      KOERPER, KOERPER_DUNKEL, KOERPER_HELL, KRAFT, LW_ACHSE,
                      LW_BAHN, LW_KURVE, ORT, TEXT, mische)
from kap3 import HAUT, KRAFT_HELL  # noqa: F401

P = geo.P
BAHN = mische(TEXT, (1, 1, 1), 0.2)
GESCHW_HELL = mische(GESCHW, (1, 1, 1), 0.4)
ORT_HELL = mische(ORT, (1, 1, 1), 0.4)
SONNE = BESCHL
KUGEL2 = mische(ORT, (1, 1, 1), 0.55)


def kreuz(s, p, d=0.09, farbe=TEXT, lw=1.1):
    for a, b in ((P(-d, -d), P(d, d)), (P(-d, d), P(d, -d))):
        s.linie([p + a, p + b], farbe=farbe, lw=lw, z=8)


POSE_ZIEHEN = dict(rumpf=74, oberarm_v=232, unterarm_v=214, oberarm_h=-60,
                   unterarm_h=-20, oberschenkel_v=-58, unterschenkel_v=-96,
                   oberschenkel_h=-122, unterschenkel_h=-128)


@abbildung("stabhochsprung")
def stabhochsprung():
    s = Skizze("stabhochsprung")
    h = 3.0
    for x, f, lab, unten in ((0, GESCHW, r"$E_\tx{kin}$", r"(1) Einstich"),
                             (3.0, ORT, r"$E_\tx{pot}$", r"(2) Endhöhe")):
        s.verlauf([P(x, 0), P(x + 1, 0), P(x + 1, h), P(x, h)],
                  c1=mische(f, (1, 1, 1), 0.25), c2=f, richtung=(1, 0),
                  kontur=None, z=2)
        s.text(P(x + 0.5, h / 2), lab, anker="c", farbe=(1, 1, 1))
        s.text(P(x + 0.5, -0.12), unten, anker="s")
    s.pfeil(P(1.3, h / 2), P(2.7, h / 2), farbe=HILF, lw=0.9)
    s.linie([P(-0.3, 0), P(4.3, 0)], farbe=TEXT, lw=0.7)
    s.hilfslinie([P(-0.3, h), P(4.3, h)])
    s.text(P(4.38, h), r"$E_\tx{ges}$", anker="e")
    return s


@abbildung("arbeit-schlitten")
def arbeit_schlitten():
    s = Skizze("arbeit-schlitten")
    s.boden(P(-0.6, 0), P(6.6, 0))
    s.linie(np.vstack([[P(-0.15, 0.08)], geo.kreis(P(1.55, 0.26), 0.18, -90,
                                                    20, 20)]),
            farbe=KONTUR, lw=1.3, z=3)
    for x in (0.25, 1.15):
        s.linie([P(x, 0.08), P(x, 0.16)], farbe=KONTUR, lw=1.0, z=3)
    klotz(s, P(0.7, 0.16), 1.4, 0.48)
    al = 30
    Z = P(1.4, 0.45)
    from abb.figur import becken_fuer, figur, gelenke
    Hp = 2.1
    b0 = becken_fuer(POSE_ZIEHEN, Hp, boden=0.0, x=0.0)
    hand0 = gelenke(b0, POSE_ZIEHEN, Hp)["hand_v"]
    Hd = Z + (hand0[1] - Z[1]) / np.sin(np.radians(al)) * geo.richtung(al)
    s.linie([Z, Hd], farbe=HILF, lw=0.8, z=3)
    figur(s, b0 + P(Hd[0] - hand0[0], 0), POSE_ZIEHEN, H=Hp, z=5)
    # Kraft am Seil, Zerlegung daneben über dem Schlitten
    s.pfeil(Z, Z + 0.75 * geo.richtung(al), farbe=KRAFT,
            label=r"$\vec F$", wo="mitte", z=7)
    Q = P(-0.8, 1.4)
    F = 1.9 * geo.richtung(al)
    Fp = P(F[0], 0)
    s.hilfslinie([Q + F, Q + Fp])
    s.pfeil(Q, Q + F, farbe=KRAFT, label=r"$\vec F$", wo="mitte", z=7)
    s.pfeil(Q, Q + Fp, farbe=KRAFT_HELL, label=r"$\vec F_\parallel$",
            wo="mitte-r", z=7)
    s.winkelbogen(Q, 0, al, r=0.8, label=r"$\alpha$", abstand=0.1)
    s.pfeil(P(0, -0.55), P(2.4, -0.55), farbe=ORT,
            label=r"$\Delta\vec r_{12}$", z=6)
    return s


@abbildung("arbeit")
def arbeit():
    s = Skizze("arbeit")
    k = 1.1
    A, B = P(0, 0), P(5.2, 1.4) * k
    kurve = geo.bezier(A, P(1.5, 1.6) * k, P(3.5, 0.2) * k, B)
    s.linie(kurve, farbe=BAHN, lw=LW_BAHN, z=3)
    Pp, t = geo.bogenpunkt(kurve, 0.44)
    t = geo.einheit(t)
    F = P(1.25, 1.25)
    Fpar = (F @ t) * t
    s.linie([Pp, Pp + Fpar], farbe=mische(KRAFT, (1, 1, 1), 0.7), lw=3.5,
            z=4)
    s.hilfslinie([Pp + F, Pp + Fpar])
    s.rechter_winkel(Pp + Fpar, -t, F - Fpar, s=0.15)
    s.pfeil(Pp, Pp + F, farbe=KRAFT, label=r"$\vec F$", z=7)
    s.text(Pp + Fpar + P(0.12, -0.16), r"$F_\parallel = F\cos\theta$",
           anker="se", farbe=KRAFT)
    s.pfeil(Pp, Pp + 0.6 * t, farbe=ORT, z=7)
    s.text(Pp + 0.3 * t + 0.12 * P(t[1], -t[0]), r"$\dd\vec r$", anker="sw",
           farbe=ORT)
    s.winkelbogen(Pp, geo.winkel(t), geo.winkel(F), r=0.5, label=r"$\theta$")
    for q, lab, a in ((A, r"$A$", "s"), (B, r"$B$", "s")):
        s.punkt(q, z=8)
        s.text(q + P(0, -0.12), lab, anker=a)
    s.punkt(Pp, z=8)
    return s


@abbildung("feder-spannen")
def feder_spannen():
    s = Skizze("feder-spannen")
    s.boden(P(0, -0.2), P(0, 1.2), seite=1)
    l, x0 = 3.0, 4.1          # gestauchtes Federende, Ruhelage
    s.feder(P(0, 0.5), P(l, 0.5), windungen=10, breite=0.3)
    finger = np.vstack([[P(5.2, 0.3)], [P(l + 0.2, 0.3)],
                        geo.kreis(P(l + 0.2, 0.51), 0.21, -90, -270, 20),
                        [P(5.2, 0.72)]])
    s.verlauf(finger, c1=HAUT, c2=mische(BESCHL, (1, 1, 1), 0.45),
              richtung=(0, -1), z=4)
    # Kraftpaar im Kontaktpunkt C, auf derselben Wirkungslinie
    C = P(l, 0.51)
    s.pfeil(C, C + P(-1.1, 0), farbe=KRAFT, lw=1.4, z=8)
    s.text(C + P(-0.55, 0.32),
           r"$\vec F_{\tx{Finger}\to\tx{Feder}} = Dx\,\uv x$",
           anker="n", farbe=KRAFT)
    s.pfeil(C, C + P(1.1, 0), farbe=KRAFT_HELL, lw=1.4, z=8)
    s.text(C + P(0.15, -0.3),
           r"$\vec F_{\tx{Feder}\to\tx{Finger}} = -Dx\,\uv x$",
           anker="se", farbe=KRAFT_HELL)
    s.punkt(C, z=9)
    s.pfeil(P(-0.4, -0.8), P(5.8, -0.8), farbe=TEXT, lw=LW_ACHSE, klein=True,
            label=r"$x$")
    for x, lab in ((x0, r"$0$"), (l, r"$-\ell$")):
        s.linie([P(x, -0.7), P(x, -0.9)], farbe=TEXT, lw=0.6)
        s.text(P(x, -0.95), lab, anker="s")
    s.hilfslinie([P(l, -0.7), P(l, 0.3)])
    return s


@abbildung("konservativ")
def konservativ():
    s = Skizze("konservativ")
    k = 1.1
    A, B = P(0, 0), P(4.5, 1.5) * k
    g1 = geo.bezier(A, P(0.5, 2.2) * k, P(3, 2.6) * k, B)
    g2 = geo.bezier(A, P(1.5, -0.9) * k, P(3.6, -0.4) * k, B)
    for g, f, lab, a, w in ((g1, ORT, r"$\Gamma_1$", "n", 0.45),
                            (g2, GESCHW, r"$\Gamma_2$", "s", 0.5)):
        s.linie(g, farbe=f, lw=LW_BAHN, z=3)
        m, t = geo.bogenpunkt(g, w)
        s.pfeil(m - 0.01 * t, m + 0.05 * geo.einheit(t), farbe=f, lw=LW_BAHN,
                z=4)
        nrm = P(-t[1], t[0]) * (1 if a == "n" else -1)
        s.text(m + 0.15 * geo.einheit(nrm), lab, anker=a, farbe=f)
    s.punkt(A, z=8)
    s.punkt(B, z=8)
    s.text(A + P(-0.12, 0), r"$\vec r_1$", anker="w")
    s.text(B + P(0.12, 0), r"$\vec r_2$", anker="e")
    s.text(P(5.6, 0.6), r"$\displaystyle\int_{\Gamma_1}\vec F\cdot\dd\vec r"
           r" = \int_{\Gamma_2}\vec F\cdot\dd\vec r$", anker="e")
    return s


@abbildung("dissipativ")
def dissipativ():
    s = Skizze("dissipativ")
    ebene = [P(-1.0, -0.5), P(5.35, -0.5), P(6.6, 2.0), P(0.25, 2.0)]
    s.verlauf(ebene, c1=mische(KOERPER, (1, 1, 1), 0.55), c2=KOERPER,
              richtung=(0, 1), z=1)
    rng = np.random.default_rng(3)
    for _ in range(140):
        u, v = rng.uniform(0.03, 0.97, 2)
        q = ebene[0] + u * (ebene[1] - ebene[0]) + v * (ebene[3] - ebene[0])
        s.punkt(q, farbe=mische(KOERPER_DUNKEL, (1, 1, 1), 0.2), r=0.012,
                z=1.5)
    A, B = P(1.3, 0.5), P(4.6, 0.5)
    C, D = P(5.2, 1.55), P(1.9, 1.55)
    ecken = [A, B, C, D, A]
    s.linie(ecken, farbe=BAHN, lw=LW_BAHN, z=3)
    for a, b in zip(ecken[:-1], ecken[1:]):
        m = a + 0.55 * (b - a)
        s.pfeil(m - 0.01 * (b - a), m + 0.04 * geo.einheit(b - a),
                farbe=BAHN, lw=LW_BAHN, z=4)
    klotz(s, A + P(0, -0.15), 0.46, 0.3, z=5)
    s.pfeil(A + P(0.3, -0.32), A + P(1.1, -0.32), farbe=GESCHW,
            label=r"$\vec v$", z=7)
    s.pfeil(A + P(-0.28, 0), A + P(-1.0, 0), farbe=KRAFT,
            label=r"$\vec F_\tx{Reib}$", wo="mitte", z=7)
    s.text(P(6.75, 1.0), r"$\displaystyle\oint\vec F_\tx{Reib}\cdot\dd\vec r"
           r" < 0$", anker="e")
    return s


@abbildung("potentiale")
def potentiale():
    s = Skizze("potentiale")
    g = Graph(s, 0, 1.0, 1.0)
    g.achsen(-2.0, 2.1, -0.2, 2.6, r"$x$", r"$U$")
    x = np.linspace(-1.75, 1.75, 100)
    g.kurve(x, 0.75 * x * x, farbe=ENERGIE, lw=LW_KURVE, z=3)
    s.text(P(1.9, 2.0), r"$U = \frac12Dx^2$", anker="e", farbe=ENERGIE)
    for x0, d in ((1.2, -0.85), (-1.0, 0.7)):
        q = P(x0, 0.75 * x0 ** 2)
        s.pfeil(q, q + P(d, 0), farbe=KRAFT, label=r"$F$", wo="mitte"
                if d > 0 else "mitte-r", z=7)
        kugel(s, q, 0.08, farbe=mische(TEXT, (1, 1, 1), 0.35), z=8)
    s.text(P(0, -0.6), r"(a) Feder, $F = -\dd U/\dd x = -Dx$", anker="s")
    o = P(4.2, 1.4)
    g2 = Graph(s, 0, 1.0, 1.0, ursprung=o)
    g2.achsen(0, 4.3, -2.2, 1.0, r"$r$", r"$U$")
    r = np.linspace(0.42, 4.0, 100)
    g2.kurve(r, -0.85 / r, farbe=ENERGIE, lw=LW_KURVE, z=3)
    s.text(g2(1.45, -1.25), r"$U_G = -G\frac{m_1m_2}{r}$", anker="e",
           farbe=ENERGIE)
    q = g2(1.6, -0.85 / 1.6)
    s.pfeil(q, q + P(-0.8, 0), farbe=KRAFT, label=r"$F$", wo="mitte-r", z=7)
    kugel(s, q, 0.08, farbe=mische(TEXT, (1, 1, 1), 0.35), z=8)
    s.text(g2(3.4, 0.08), r"$U\to0$", anker="n", farbe=HILF)
    s.text(P(6.2, -0.6), r"(b) Gravitation", anker="s")
    return s


@abbildung("hohmann")
def hohmann():
    s = Skizze("hohmann")
    rE, rM = 1.7, 2.6
    a, c = (rE + rM) / 2, (rM - rE) / 2
    b = np.sqrt(a * a - c * c)
    O = P(0, 0)
    kugel(s, O, 0.25, farbe=SONNE, z=4)
    s.text(P(0, -0.32), r"Sonne", anker="s")
    s.linie(geo.kreis(O, rE), farbe=ORT, lw=1.0, z=2)
    s.linie(geo.kreis(O, rM), farbe=mische(KRAFT, (0, 0, 0), 0.3), lw=1.0,
            z=2)
    ell = geo.ellipse(P(-c, 0), a, b, 0, 180)
    s.linie(ell, farbe=GESCHW, lw=1.4, strich=(0, (5, 2.5)), z=3)
    kugel(s, P(rE, 0), 0.1, farbe=ORT, z=6)
    kugel(s, P(-rM, 0), 0.1, farbe=mische(KRAFT, (0, 0, 0), 0.3), z=6)
    bes1 = object()
    s.linie([P(rE + 0.07, -0.07), P(rM + 0.18, -1.0)], farbe=TEXT, lw=0.45,
            besitzer=bes1)
    s.text(P(rM + 0.22, -1.0), r"(1) Erde", anker="e", besitzer=bes1)
    s.text(P(-rM - 0.15, -0.05), r"(3) Mars", anker="sw")
    bes = object()
    q = geo.ellipse(P(-c, 0), a, b, 105, 105, 1)[0]
    s.linie([q, P(0, rM + 0.12)], farbe=GESCHW, lw=0.45, besitzer=bes)
    s.text(P(0, rM + 0.16), r"(2) Hohmann-Ellipse", anker="n", farbe=GESCHW,
           besitzer=bes)
    s.pfeil(P(rE, 0), P(rE, 0.9), farbe=GESCHW, z=7)
    bes2 = object()
    s.linie([P(rE + 0.05, 0.7), P(rM + 0.18, 1.0)], farbe=GESCHW, lw=0.45,
            besitzer=bes2)
    s.text(P(rM + 0.22, 1.0), r"$\vec v_\tx{Erde}+\Delta\vec v$", anker="e",
           farbe=GESCHW, besitzer=bes2)
    return s


@abbildung("schwerpunkt")
def schwerpunkt():
    s = Skizze("schwerpunkt")
    O = P(0, 0)
    pts = [P(1.0, 2.2), P(3.6, 2.6), P(4.4, 0.6)]
    ms = [1, 2, 3]
    S = sum(m * p for m, p in zip(ms, pts)) / sum(ms)
    labs = [(r"$\vec r_1$", "mitte"), (r"$\vec r_2$", "mitte"),
            (r"$\vec r_3$", "mitte-r")]
    for p, (lab, wo) in zip(pts, labs):
        s.pfeil(O, p, farbe=ORT_HELL, label=lab, wo=wo, z=5)
    bs = s.pfeil(O, S, farbe=ORT, lw=1.5, z=6)
    dS = geo.einheit(S - O)
    nS = np.array([dS[1], -dS[0]])        # rechts der Pfeilrichtung
    s.text(O + 0.62 * (S - O) + 0.1 * nS, r"$\vec r_S$",
           anker=anker_fuer(nS), farbe=ORT, besitzer=bs)
    for p, m, (lab, an) in zip(pts, ms, ((r"$m_1 = m$", "n"),
                                         (r"$m_2 = 2m$", "n"),
                                         (r"$m_3 = 3m$", "e"))):
        r = 0.14 * m ** (1 / 3) * 1.25
        kugel(s, p, r, z=7)
        off = P(0, r + 0.08) if an == "n" else P(r + 0.1, 0)
        s.text(p + off, lab, anker=an)
    kreuz(s, S)
    s.text(S + P(0.15, 0.05), r"$S$", anker="ne")
    s.punkt(O)
    s.text(O + P(-0.08, -0.08), r"$O$", anker="sw")
    return s


def _wagen(s, mitte_x, b=1.1, h=0.6, lab=None, farbe=None, y0=0.0):
    klotz(s, P(mitte_x, y0), b, h, c1=None if farbe is None else
          mische(farbe, (1, 1, 1), 0.6), c2=None if farbe is None else farbe)
    if lab:
        s.text(P(mitte_x, y0 + h / 2), lab, anker="c")


def _pfeil_oben(s, a, b, farbe, lab):
    """Waagrechter Pfeil, Beschriftung über der Spitze, von der Kugel am
    Pfeilfuss weg nach aussen laufend (sonst läge sie auf der Kugel)."""
    s.pfeil(a, b, farbe=farbe)
    if b[0] > a[0]:
        s.text(P(b[0] - 0.2, 0.1), lab, anker="ne", farbe=farbe)
    else:
        s.text(P(b[0] + 0.2, 0.1), lab, anker="nw", farbe=farbe)


@abbildung("stoss-phasen")
def stoss_phasen():
    s = Skizze("stoss-phasen")
    r1, r2 = 0.25, 0.31
    # (1) vorher
    kugel(s, P(0, 0), r1)
    kugel(s, P(3.0, 0), r2, farbe=KUGEL2)
    _pfeil_oben(s, P(r1, 0), P(r1 + 0.75, 0), GESCHW, r"$\vec v_{1,A}$")
    _pfeil_oben(s, P(3.0 - r2, 0), P(3.0 - r2 - 0.45, 0), GESCHW, r"$\vec v_{2,A}$")
    s.text(P(1.5, -0.55), r"(1) vorher:", anker="s")
    s.text(P(1.5, -0.95), r"keine Wechselwirkung", anker="s")
    # (2) Stoss
    x1 = 5.6
    x2 = x1 + r1 + r2 - 0.04
    kugel(s, P(x1, 0), r1)
    kugel(s, P(x2, 0), r2, farbe=KUGEL2)
    kp = P(x1 + r1 - 0.02, 0)
    w = np.radians(np.arange(0, 361, 15))
    rr = np.where(np.arange(len(w)) % 2 == 0, 0.2, 0.1)
    s.linie(kp + np.column_stack([rr * np.cos(w), rr * np.sin(w)]),
            farbe=BESCHL, lw=0.8, z=9)
    _pfeil_oben(s, P(x1 - r1, 0), P(x1 - r1 - 0.55, 0), KRAFT, r"$\vec F_{21}$")
    _pfeil_oben(s, P(x2 + r2, 0), P(x2 + r2 + 0.55, 0), KRAFT, r"$\vec F_{12}$")
    s.text(P(x1 + 0.28, -0.55), r"(2) Stoss:", anker="s")
    s.text(P(x1 + 0.28, -0.95), r"kurze Wechselwirkung", anker="s")
    # (3) nachher
    x0 = 9.1
    kugel(s, P(x0, 0), r1)
    kugel(s, P(x0 + 1.9, 0), r2, farbe=KUGEL2)
    _pfeil_oben(s, P(x0 - r1, 0), P(x0 - r1 - 0.45, 0), GESCHW, r"$\vec v_{1,E}$")
    _pfeil_oben(s, P(x0 + 1.9 + r2, 0), P(x0 + 1.9 + r2 + 0.6, 0), GESCHW, r"$\vec v_{2,E}$")
    s.text(P(x0 + 0.95, -0.55), r"(3) nachher:", anker="s")
    s.text(P(x0 + 0.95, -0.95), r"keine Wechselwirkung", anker="s")
    return s


@abbildung("stoss-1d")
def stoss_1d():
    s = Skizze("stoss-1d")
    for y, lab, x1, x2, v1, v2 in ((0, "vorher", 1.0, 4.5, True, False),
                                   (-1.7, "nachher", 2.5, 5.6, False, True)):
        s.boden(P(-0.3, y), P(7.8, y))
        _wagen(s, x1, lab=r"$m_1$", y0=y)
        _wagen(s, x2, lab=r"$m_2$", farbe=KUGEL2, y0=y)
        s.text(P(-0.45, y + 0.3), lab, anker="w")
        if v1:
            s.pfeil(P(x1 + 0.6, y + 0.3), P(x1 + 1.9, y + 0.3), farbe=GESCHW,
                    label=r"$v_{1,A}$", wo="mitte")
            s.text(P(x2, y + 0.68), r"$v_{2,A} = 0$", anker="n",
                   farbe=GESCHW)
        else:
            s.text(P(x1, y + 0.68), r"$v_{1,E} = 0$", anker="n",
                   farbe=GESCHW)
            s.pfeil(P(x2 + 0.6, y + 0.3), P(x2 + 1.9, y + 0.3), farbe=GESCHW,
                    label=r"$v_{2,E}$", wo="mitte")
    return s


@abbildung("stoss-grenzfaelle")
def stoss_grenzfaelle():
    s = Skizze("stoss-grenzfaelle")
    r1, r2 = 0.25, 0.4
    s.text(P(1.6, 0.75), r"vorher", anker="n")
    s.text(P(6.6, 0.75), r"nachher", anker="n")

    def k1(p):
        kugel(s, p, r1)
        s.text(p, r"$1$", anker="c")

    def k2(p):
        kugel(s, p, r2, farbe=KUGEL2)
        s.text(p, r"$2$", anker="c")

    def wand(x):
        s.boden(P(x, -0.5), P(x, 0.5), seite=1)

    # (a)
    s.text(P(-2.9, 0), r"(a) $m_1\ll m_2$", anker="e")
    k1(P(0.9, 0))
    s.pfeil(P(0.9 + r1, 0), P(1.8 + r1, 0), farbe=GESCHW,
            label=r"$v_{1,A}$", wo="mitte")
    wand(2.6)
    k1(P(6.6, 0))
    s.pfeil(P(6.6 - r1, 0), P(5.7 - r1, 0), farbe=GESCHW,
            label=r"$-v_{1,A}$", wo="mitte-r")
    wand(7.6)
    # (b)
    y = -1.6
    s.text(P(-2.9, y), r"(b) voll inelastisch", anker="e")
    k1(P(0.9, y))
    s.pfeil(P(0.9 + r1, y), P(1.8 + r1, y), farbe=GESCHW, label=r"$v_1$",
            wo="mitte")
    k2(P(2.6, y))
    k1(P(5.9, y))
    k2(P(5.9 + r1 + r2, y))
    s.pfeil(P(5.9 + r1 + 2 * r2, y), P(5.9 + r1 + 2 * r2 + 0.6, y),
            farbe=GESCHW, label=r"$v_S$", wo="mitte")
    # (c)
    y = -3.2
    s.text(P(-2.9, y), r"(c) teilelastisch", anker="e")
    k1(P(0.9, y))
    s.pfeil(P(0.9 + r1, y), P(1.8 + r1, y), farbe=GESCHW,
            label=r"$v_{1,A}$", wo="mitte")
    k2(P(2.6, y))
    k1(P(5.4, y))
    s.pfeil(P(5.4 + r1, y), P(5.4 + r1 + 0.35, y), farbe=GESCHW, klein=True,
            label=r"$v_{1,E}$", wo="mitte", abstand=0.2)
    k2(P(7.0, y))
    s.pfeil(P(7.0 + r2, y), P(7.0 + r2 + 0.65, y), farbe=GESCHW,
            label=r"$v_{2,E}$", wo="mitte")
    return s


@abbildung("rueckstoss")
def rueckstoss():
    s = Skizze("rueckstoss")
    from abb.figur import becken_fuer, figur
    pw = dict(rumpf=92, oberarm_v=8, unterarm_v=4, oberarm_h=-120,
              unterarm_h=-95, oberschenkel_v=-75, unterschenkel_v=-95,
              oberschenkel_h=-105, unterschenkel_h=-100)
    Hp = 1.7
    g = figur(s, becken_fuer(pw, Hp, S=P(-0.2, 0.85)), pw, H=Hp, z=5)
    s.text(P(-0.95, 0.1), r"$m_2$", anker="w")
    G = P(1.6, 1.0)
    kugel(s, G, 0.12, farbe=mische(TEXT, (1, 1, 1), 0.35), z=7)
    s.text(G + P(0, 0.18), r"$m_1$", anker="n")
    s.pfeil(G + P(0.16, 0), G + P(1.56, 0), farbe=GESCHW, label=r"$\vec v_1$",
            wo="mitte")
    s.pfeil(P(-0.55, 0.75), P(-1.2, 0.75), farbe=GESCHW, label=r"$\vec v_2$",
            wo="mitte-r")
    Sp = P(0.55, 0.32)
    kreuz(s, Sp, d=0.07, farbe=HILF)
    s.text(Sp + P(0.13, 0), r"$S$ ruht", anker="e", farbe=HILF)
    return s


@abbildung("autounfall")
def autounfall():
    s = Skizze("autounfall")
    strasse = mische(TEXT, (1, 1, 1), 0.92)
    s.flaeche([P(-3.2, -0.45), P(3.0, -0.45), P(3.0, 0.45), P(-3.2, 0.45)],
              farbe=strasse, kontur=None, z=0.5)
    s.flaeche([P(-0.45, -3.0), P(0.45, -3.0), P(0.45, 2.6), P(-0.45, 2.6)],
              farbe=strasse, kontur=None, z=0.5)
    klotz(s, P(-2.25, -0.22), 0.9, 0.44, z=2)
    s.verlauf([P(-0.25, -2.6), P(0.25, -2.6), P(0.25, -1.5), P(-0.25, -1.5)],
              c1=mische(ORT, (1, 1, 1), 0.75), c2=mische(ORT, (1, 1, 1), 0.4),
              richtung=(1, -0.3), z=2)
    p1, p2 = P(1.8, 0), P(0, 1.4)
    s.pfeil(P(-1.75, 0), P(-0.75, 0), farbe=GESCHW, label=r"$\vec v_{1,A}$",
            wo="mitte", abstand=0.56)
    s.pfeil(P(0, -1.45), P(0, -0.55), farbe=GESCHW, label=r"$\vec v_{2,A}$",
            wo="mitte-r", abstand=0.56)
    vE = 1.0 * geo.einheit(p1 + p2) * 2.0
    s.pfeil(P(0, 0), vE, farbe=GESCHW, lw=1.5, label=r"$\vec v_E$", z=7)
    s.punkt(P(0, 0), z=8)
    o = P(4.3, -1.6)
    s.pfeil(o, o + p1, farbe=ORT_HELL, label=r"$m_1\vec v_{1,A}$",
            wo="mitte-r")
    s.pfeil(o + p1, o + p1 + p2, farbe=ORT_HELL, label=r"$m_2\vec v_{2,A}$",
            wo="mitte-r")
    s.pfeil(o, o + p1 + p2, farbe=ORT, lw=1.5, label=r"$M\vec v_E$",
            wo="mitte")
    return s


@abbildung("billard")
def billard():
    s = Skizze("billard")
    r = 0.4
    K2 = P(3, 0)
    K1 = K2 + 2 * r * geo.richtung(210)
    v = 1.6
    s.pfeil(K1 + P(-2.9, 0), K1 + P(-2.9 + v, 0), farbe=GESCHW,
            label=r"$\vec v_{1,A}$", wo="mitte")
    s.hilfslinie([K1 + P(-1.3, 0), K1 + P(-r, 0)])
    kugel(s, K1, r)
    kugel(s, K2, r, farbe=KUGEL2)
    s.text(K1, r"$1$", anker="c")
    s.text(K2, r"$2$", anker="c")
    s.hilfslinie([K1, K2 + 0.25 * geo.richtung(30)])
    v2 = v * np.cos(np.radians(30))
    v1 = v * np.sin(np.radians(30))
    s.pfeil(K2 + r * geo.richtung(30), K2 + (r + v2) * geo.richtung(30),
            farbe=GESCHW, label=r"$\vec v_{2,E}$")
    s.pfeil(K1 + r * geo.richtung(-60), K1 + (r + v1) * geo.richtung(-60),
            farbe=GESCHW, label=r"$\vec v_{1,E}$")
    o = P(6.3, -0.7)
    k = 1.75
    F = o + P(k * v, 0)
    E = o + k * v2 * geo.richtung(30)
    s.pfeil(o, F, farbe=GESCHW, label=r"$\vec v_{1,A}$", wo="mitte-r")
    s.pfeil(o, E, farbe=GESCHW_HELL, label=r"$\vec v_{2,E}$", wo="mitte")
    s.pfeil(E, F, farbe=GESCHW_HELL, label=r"$\vec v_{1,E}$", wo="mitte")
    s.rechter_winkel(E, o - E, F - E, s=0.22)
    return s


@abbildung("sps")
def sps():
    s = Skizze("sps")
    O, S, M = P(0, 0), P(3.2, 1.3), P(2.0, 2.8)
    for o, lx, ly in ((O, "x", "y"), (S, "x'", "y'")):
        s.pfeil(o, o + P(0.9, 0), farbe=TEXT, lw=LW_ACHSE, klein=True,
                label=f"${lx}$")
        s.pfeil(o, o + P(0, 0.9), farbe=TEXT, lw=LW_ACHSE, klein=True,
                label=f"${ly}$")
    s.text(O + P(-0.08, -0.08), r"LS", anker="sw")
    s.text(S + P(0.08, -0.08), r"$\BS$", anker="se")
    s.pfeil(O, S, farbe=ORT, label=r"$\vec r_S$", wo="mitte-r")
    s.pfeil(O, M, farbe=ORT, label=r"$\vec r_i$", wo="mitte")
    s.pfeil(S, M, farbe=ORT_HELL, label=r"$\vec r_i^{\,\prime}$",
            wo="mitte")
    kugel(s, M, 0.1, z=7)
    s.text(M + P(0, 0.16), r"$m_i$", anker="n")
    s.text(P(1.6, -0.6), r"(a) $\vec r_i = \vec r_S + \vec r_i^{\,\prime}$",
           anker="s")
    o = P(7.4, 1.6)
    x1, x2 = -1.6, 0.8            # m2 = 2 m1, Schwerpunkt bei 0
    for y, titel, vor in ((0.8, "vorher", True), (-1.0, "nachher", False)):
        s.text(o + P(0, y + 0.75), titel, anker="n")
        a, b = o + P(x1, y), o + P(x2, y)
        kugel(s, a, 0.09, z=7)
        kugel(s, b, 0.13, farbe=KUGEL2, z=7)
        kreuz(s, o + P(0, y), d=0.07, farbe=HILF)
        s.text(o + P(0, y - 0.12), r"$S$", anker="s", farbe=HILF)
        if vor:
            s.pfeil(a + P(0.12, 0), a + P(0.82, 0), farbe=GESCHW,
                    label=r"$\vec v_{1,A}'$", wo="mitte")
            s.pfeil(b + P(-0.16, 0), b + P(-0.51, 0), farbe=GESCHW,
                    label=r"$\vec v_{2,A}'$", wo="mitte-r")
        else:
            s.pfeil(a + P(-0.12, 0), a + P(-0.82, 0), farbe=GESCHW,
                    label=r"$\vec v_{1,E}'$", wo="mitte-r")
            s.pfeil(b + P(0.16, 0), b + P(0.51, 0), farbe=GESCHW,
                    label=r"$\vec v_{2,E}'$", wo="mitte")
    s.text(o + P(0, -2.1), r"(b) elastisch im $\BS$", anker="s")
    return s


@abbildung("swingby")
def swingby():
    s = Skizze("swingby")
    kugel(s, P(0, 0), 0.6, farbe=SONNE, z=3)
    s.text(P(0, 0), r"Jupiter", anker="c", farbe=(1, 1, 1), groesse=7)
    s.pfeil(P(0.6, 0), P(1.9, 0), farbe=mische(KRAFT, (0, 0, 0), 0.2),
            label=r"$\vec v_S\approx\vec v_\tx{Jupiter}$")
    b1 = geo.bezier(P(3.8, 1.6), P(0.8, 1.3), P(-1.4, 0.6), P(-1.0, -0.2), 80)
    b2 = geo.bezier(P(-1.0, -0.2), P(-0.6, -1.0), P(1.6, -1.5), P(4.4, -1.6),
                    80)
    s.linie(np.vstack([b1, b2[1:]]), farbe=ORT, lw=1.3, strich=(0, (5, 2.5)),
            z=2)
    s.pfeil(P(5.0, 1.71), P(3.9, 1.61), farbe=GESCHW, label=r"$\vec v_{1,A}$",
            wo="mitte-r")
    s.pfeil(P(4.4, -1.6), P(6.4, -1.6), farbe=GESCHW, lw=1.5,
            label=r"$\vec v_{1,E}$", wo="mitte")
    return s


@abbildung("rakete")
def rakete():
    s = Skizze("rakete")
    for sg in (1, -1):
        y = 0.35 + sg * 0.35
        s.verlauf([P(0, y), P(0.55, y), P(-0.35, y + sg * 0.3)],
                  c1=mische(KRAFT, (1, 1, 1), 0.5), c2=KRAFT, richtung=(1, 0),
                  z=2)
    rumpf = np.vstack([[P(0, 0), P(2.6, 0)],
                       geo.bezier(P(2.6, 0), P(3.0, 0.02), P(3.3, 0.2),
                                  P(3.35, 0.35), 20),
                       geo.bezier(P(3.35, 0.35), P(3.3, 0.5), P(3.0, 0.68),
                                  P(2.6, 0.7), 20), [P(0, 0.7)]])
    s.verlauf(rumpf, c1=mische(KOERPER, (1, 1, 1), 0.5), c2=KOERPER_DUNKEL,
              richtung=(0, -1), z=3)
    s.text(P(1.4, 0.35), r"$m$", anker="c")
    s.pfeil(P(3.55, 0.35), P(4.75, 0.35), farbe=GESCHW,
            label=r"$\vec v_\tx{R}+\Delta\vec v_\tx{R}$")
    for y, d in ((0.35, 1.0), (0.15, 0.7), (0.55, 0.75)):
        kugel(s, P(-0.6 - d * 0.3, y), 0.08, farbe=BESCHL, kontur=None, z=2)
    G = P(-1.5, 0.35)
    kugel(s, G, 0.17, farbe=BESCHL, z=3)
    s.text(G + P(0, -0.25), r"$\Delta\mu$", anker="s")
    s.pfeil(G + P(-0.2, 0), G + P(-1.3, 0), farbe=GESCHW,
            label=r"$\vec v_\tx{rel}+\vec v_\tx{R}$")
    return s


@abbildung("drehimpuls")
def drehimpuls():
    s = Skizze("drehimpuls")
    k = 1.1
    eb = [P(-1.3, -0.5) * k, P(4.0, -0.5) * k, P(5.0, 1.0) * k,
          P(-0.3, 1.0) * k]
    s.verlauf(eb, c1=mische(KOERPER, (1, 1, 1), 0.65), c2=KOERPER,
              richtung=(0, 1), z=1, lw=0.6)
    O, Pp = P(0, 0), P(2.4, 0.1) * k
    pv = P(1.0, 0.75) * k
    s.pfeil(O, Pp, farbe=ORT, label=r"$\vec r$", wo="mitte-r", z=5)
    s.pfeil(O, pv, farbe=GESCHW_HELL, strich=(0, (3, 2)), z=4)
    s.pfeil(Pp, Pp + pv, farbe=GESCHW, label=r"$\vec p = m\vec v$",
            wo="mitte-r", z=6)
    s.pfeil(O, P(0, 2.3) * k, farbe=DREH, lw=1.6,
            label=r"$\vec L = \vec r\times\vec p$", z=6)
    s.drehpfeil(P(0, 1.5) * k, 0.5 * k, -20, 250, ry=0.17 * k, farbe=DREH,
                lw=0.8, z=7)
    s.punkt(O, z=8)
    s.text(O + P(-0.1, 0), r"$O$", anker="w")
    kugel(s, Pp, 0.09, z=7)
    return s


@abbildung("flaechensatz")
def flaechensatz():
    s = Skizze("flaechensatz")
    p, e = 1.6, 0.45

    def r(phi):
        return p / (1 + e * np.cos(np.radians(phi)))

    def pkt(phi):
        return r(phi) * geo.richtung(phi)

    def flaeche(a, b):
        w = np.linspace(a, b, 400)
        return 0.5 * np.trapezoid(r(w) ** 2, np.radians(w))

    A1 = flaeche(-30, 30)
    lo, hi = 0.1, 30.0
    for _ in range(60):
        m = (lo + hi) / 2
        if flaeche(180 - m, 180 + m) < A1:
            lo = m
        else:
            hi = m
    d = (lo + hi) / 2
    w = np.linspace(0, 360, 300)
    s.linie(np.array([pkt(x) for x in w]), farbe=BAHN, lw=LW_BAHN, z=3)
    for a, b, f in ((-30, 30, ORT), (180 - d, 180 + d, GESCHW)):
        sek = np.vstack([[P(0, 0)], [pkt(x) for x in np.linspace(a, b, 40)]])
        s.flaeche(sek, farbe=mische(f, (1, 1, 1), 0.65), kontur=f, lw=0.6,
                  z=2)
    s.text(pkt(0) + P(0.12, 0), r"$\Delta A$", anker="e", farbe=ORT)
    s.text(pkt(180) + P(-0.12, 0), r"$\Delta A$", anker="w", farbe=GESCHW)
    kugel(s, P(0, 0), 0.13, farbe=SONNE, z=5)
    s.text(P(0, -0.18), r"$M$", anker="s")
    s.text(P(-1.0, 2.45), r"gleiche Zeiten $\Delta t$", anker="n")
    s.text(P(-1.0, 2.05), r"gleiche Flächen", anker="n")
    return s


@abbildung("zweikoerper")
def zweikoerper():
    s = Skizze("zweikoerper")
    O, A, B = P(0, 0), P(1.2, 2.4), P(5.4, 1.2)
    S = A + 0.3 * (B - A)
    s.pfeil(O, A, farbe=ORT, label=r"$\vec r_1$", wo="mitte")
    s.pfeil(O, B, farbe=ORT, label=r"$\vec r_2$", wo="mitte-r")
    s.pfeil(O, S, farbe=HILF, label=r"$\vec r_S$", wo="mitte-r")
    s.pfeil(A, B - 0.3 * geo.einheit(B - A), farbe=ORT_HELL, lw=1.2,
            label=r"$\vec r_{12}$", wo="mitte")
    kugel(s, A, 0.4, z=7)
    kugel(s, B, 0.3, farbe=KUGEL2, z=7)
    s.text(A, r"$m_1$", anker="c")
    s.text(B, r"$m_2$", anker="c", groesse=8)
    kreuz(s, S, d=0.08)
    s.text(S + P(0, 0.15), r"$S$", anker="n")
    s.punkt(O)
    s.text(O + P(-0.08, -0.08), r"$O$", anker="sw")
    return s


@abbildung("ellipse")
def ellipse():
    s = Skizze("ellipse")
    a, b = 3.0, 2.0
    c = np.sqrt(a * a - b * b)
    e, p = c / a, b * b / a
    s.flaeche(geo.ellipse(P(0, 0), a, b), farbe=mische(KOERPER, (1, 1, 1), .6),
              kontur=None, z=0.5)
    s.linie(geo.ellipse(P(0, 0), a, b), farbe=BAHN, lw=LW_BAHN, z=3)
    s.linie([P(-3.6, 0), P(3.8, 0)], farbe=HILF, lw=0.6, z=2)
    F = P(c, 0)
    kugel(s, F, 0.14, farbe=SONNE, z=6)
    s.text(F + P(0, -0.2), r"$S$", anker="s")
    s.punkt(P(0, 0))
    s.mass(P(-a, -0.3), P(0, -0.3), r"$a$", versatz=0, anker="s")
    s.mass(P(-0.3, 0), P(-0.3, b), r"$b$", versatz=0, anker="w")
    s.mass(P(0, 0.3), P(c, 0.3), r"$\varepsilon a$", versatz=0, anker="n")
    s.linie([F, F + P(0, p)], farbe=GESCHW, lw=1.2, z=5)
    s.text(F + P(-0.1, 0.6 * p), r"$p$", anker="w", farbe=GESCHW)
    phi = 130
    rr = p / (1 + e * np.cos(np.radians(phi)))
    Q = F + rr * geo.richtung(phi)
    s.pfeil(F, Q, farbe=ORT, label=r"$\vec r$", wo="mitte-r")
    kugel(s, Q, 0.09, z=7)
    s.winkelbogen(F, 0, phi, r=0.4, label=r"$\varphi$")
    return s
