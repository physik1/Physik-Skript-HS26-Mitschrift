"""Abbildungen Kapitel 7 (Thermodynamik)."""
import numpy as np

from abb import Skizze, abbildung, geo
from abb.koerper import kugel
from abb.stil import (GESCHW, HILF, KONTUR, KOERPER, KOERPER_DUNKEL,  # noqa
                      KOERPER_HELL, KRAFT, METALL, METALL_DUNKEL, ORT, TEXT,
                      ENERGIE, mische)

P = geo.P


@abbildung("gaswuerfel")
def gaswuerfel():
    """Würfel mit Gasteilchen; elastischer Stoss an der Wand x = l."""
    s = Skizze("gaswuerfel")
    l = 3.2
    tief = P(1.1, 0.75)
    v = [P(0, 0), P(l, 0), P(l, l), P(0, l)]
    h = [p + tief for p in v]
    # rechte Seitenfläche (Wand x = l) hervorgehoben
    s.flaeche([v[1], h[1], h[2], v[2]], farbe=mische(ORT, (1, 1, 1), 0.78),
              kontur=KONTUR, lw=0.8, z=1)
    s.text((v[1] + h[2]) / 2 + P(0.0, 0.55), r"$A$", farbe=ORT)
    for a, b in ((v[0], v[1]), (v[1], v[2]), (v[2], v[3]), (v[3], v[0]),
                 (v[2], h[2]), (v[3], h[3]), (h[2], h[3]), (v[1], h[1]),
                 (h[1], h[2])):
        s.linie([a, b], farbe=KONTUR, lw=0.8, z=3)
    for a, b in ((v[0], h[0]), (h[0], h[1]), (h[0], h[3])):
        s.linie([a, b], farbe=KONTUR, lw=0.6, strich=(0, (2.4, 1.8)), z=2)
    s.mass(v[0] + P(0, -0.15), v[1] + P(0, -0.15), r"$l$", versatz=-0.3,
           anker="n")
    s.mass(v[0] + P(-0.15, 0), v[3] + P(-0.15, 0), r"$l$", versatz=0.3,
           anker="e")
    s.pfeil(P(-1.2, -0.9), P(-0.4, -0.9), farbe=TEXT, lw=0.6, klein=True)
    s.text(P(-0.3, -0.9), r"$x$", anker="e")
    # Teilchenbahn: zur Wand, Reflexion, zurück
    S = P(l, 1.65)
    A = P(0.85, 2.35)
    B = P(1.0, 0.75)
    s.linie([A, S, B], farbe=mische(HILF, (1, 1, 1), 0.2), lw=0.6,
            strich=(0, (3.2, 2.2)), z=2)
    d1 = geo.einheit(S - A)
    d2 = geo.einheit(B - S)
    kugel(s, A, 0.09, farbe=TEXT, z=7)
    s.pfeil(A, A + 0.95 * d1, farbe=GESCHW, z=6)
    s.text(A + 0.5 * d1 + P(0.0, 0.2), r"$\vec v_i$", anker="n",
           farbe=GESCHW)
    kugel(s, B, 0.09, farbe=TEXT, z=7)
    s.pfeil(B - 0.95 * d2, B, farbe=GESCHW, z=6)
    s.text(B - 0.5 * d2 + P(0.2, -0.2), r"$\vec v_i^{\,\prime}$",
           anker="se", farbe=GESCHW)
    # Impulsübertrag auf die Wand
    s.pfeil(S + P(0.05, 0), S + P(0.95, 0), farbe=KRAFT, z=6)
    s.text(S + P(1.3, 0), r"$\abs{\Delta\vec p_i} = 2m\abs{v_{i,x}}$",
           anker="e", farbe=KRAFT)
    return s


@abbildung("isobar-kolben")
def isobar_kolben():
    """Isobare Erwärmung: Gas unter einem belasteten, reibungsfreien
    Kolben; Wärmezufuhr von unten."""
    s = Skizze("isobar-kolben")
    b, H, h0, dh = 3.0, 4.3, 2.1, 0.9
    x0, x1 = -b / 2, b / 2
    wd = 0.14
    # Zylinderwände
    for xa in (x0 - wd, x1):
        s.flaeche([P(xa, 0), P(xa + wd, 0), P(xa + wd, H), P(xa, H)],
                  farbe=METALL, kontur=METALL_DUNKEL, lw=0.6, z=2)
    s.flaeche([P(x0 - wd, -wd), P(x1 + wd, -wd), P(x1 + wd, 0),
               P(x0 - wd, 0)], farbe=METALL, kontur=METALL_DUNKEL, lw=0.6,
              z=2)
    # Gas (nach der Erwärmung) und Anfangslage des Kolbens
    hk = 0.28
    y1 = h0 + dh
    s.flaeche([P(x0, 0), P(x1, 0), P(x1, y1), P(x0, y1)],
              farbe=mische(ORT, (1, 1, 1), 0.86), kontur=None, z=1)
    rng = np.random.default_rng(3)
    n = 0
    while n < 24:
        q = P(rng.uniform(x0 + 0.2, x1 - 0.2), rng.uniform(0.2, y1 - 0.2))
        if abs(q[0]) < 0.85 and 0.55 < q[1] < 1.25:
            continue
        if abs(q[1] - h0) < 0.18:
            continue
        n += 1
        s.punkt(q, farbe=mische(ORT, (1, 1, 1), 0.3), r=0.035, z=3)
    s.hilfslinie([P(x0, h0), P(x1, h0)], z=4)
    s.flaeche([P(x0, y1), P(x1, y1), P(x1, y1 + hk), P(x0, y1 + hk)],
              farbe=METALL_DUNKEL, kontur=KONTUR, lw=0.7, z=4)
    # Gewicht auf dem Kolben
    gb, gh = 1.3, 0.55
    s.verlauf([P(-gb / 2, y1 + hk), P(gb / 2, y1 + hk),
               P(gb / 2, y1 + hk + gh), P(-gb / 2, y1 + hk + gh)],
              c1=mische(KOERPER, (1, 1, 1), 0.25), c2=KOERPER_DUNKEL,
              richtung=(0.35, -1), z=5)
    s.text(P(0, y1 + hk + gh / 2), r"$m$", z=11)
    s.pfeil(P(0, y1 + hk + gh + 0.85), P(0, y1 + hk + gh + 0.1),
            farbe=KRAFT)
    s.text(P(0.2, y1 + hk + gh + 0.55), r"$m\vec g$", anker="e",
           farbe=KRAFT)
    # Masse: Höhenänderung
    s.mass(P(x1 + wd + 0.45, h0), P(x1 + wd + 0.45, y1), None,
           hilfslinien=False)
    s.hilfslinie([P(x1 + wd + 0.05, h0), P(x1 + wd + 0.6, h0)])
    s.hilfslinie([P(x1 + wd + 0.05, y1), P(x1 + wd + 0.6, y1)])
    s.text(P(x1 + wd + 0.7, (h0 + y1) / 2), r"$\Delta h$", anker="e")
    s.text(P(0, 0.9), r"$p,\ V,\ T$", z=11)
    s.text(P(x0 - wd - 0.25, h0), r"vorher", anker="w")
    s.hilfslinie([P(x0 - wd - 0.2, h0), P(x0 - wd, h0)])
    s.mass(P(x0, -0.75), P(x1, -0.75), r"$A$", anker="n",
           hilfslinien=False)
    # Wärmezufuhr
    for xf in (-0.7, 0.0, 0.7):
        s.pfeil(P(xf, -1.75), P(xf, -0.95), farbe=ENERGIE, lw=1.0)
    s.text(P(1.1, -1.35), r"$\delta Q$", anker="e", farbe=ENERGIE)
    return s


@abbildung("ruechardt")
def ruechardt():
    """Rüchardt-Versuch: Kugel als Kolben im Hals einer Gasflasche."""
    s = Skizze("ruechardt")
    R, r, H = 1.55, 0.26, 3.4   # Kolbenradius, Halsradius, Halslänge
    wd = 0.09
    yb = 0.0                    # Mittelpunkt des Flaschenbauchs
    y0 = yb + np.sqrt(R**2 - r**2)
    # Gasvolumen (Bauch + Hals bis zur Kugel)
    yk = y0 + 1.9               # Ruhelage der Kugel
    t0 = np.degrees(np.arcsin(r / R))
    bauch = geo.kreis(P(0, yb), R, 90 + t0, 90 - t0 + 360, 160)
    gas = np.vstack([bauch, [P(r, y0)], [P(r, yk)], [P(-r, yk)],
                     [P(-r, y0)]])
    s.flaeche(gas, farbe=mische(ORT, (1, 1, 1), 0.86), kontur=None, z=1)
    # Glaswand
    t1 = np.degrees(np.arcsin((r + wd) / (R + wd)))
    y0a = yb + np.sqrt((R + wd)**2 - (r + wd)**2)
    aussen = geo.kreis(P(0, yb), R + wd, 90 + t1, 90 - t1 + 360, 160)
    s.linie(np.vstack([[P(-r - wd, y0 + H)], [P(-r - wd, y0a)], aussen,
                       [P(r + wd, y0a)], [P(r + wd, y0 + H)]]),
            farbe=KONTUR, lw=0.8, z=3)
    s.linie(np.vstack([[P(-r, y0 + H)], [P(-r, y0)], bauch,
                       [P(r, y0)], [P(r, y0 + H)]]),
            farbe=KONTUR, lw=0.8, z=3)
    rng = np.random.default_rng(7)
    n = 0
    while n < 26:
        q = P(rng.uniform(-R + 0.25, R - 0.25), rng.uniform(-R + 0.25,
                                                            R - 0.1))
        if geo.laenge(q - P(0, yb)) > R - 0.2 or (abs(q[0]) < 0.7 and
                                                  abs(q[1]) < 0.35):
            continue
        n += 1
        s.punkt(q, farbe=mische(ORT, (1, 1, 1), 0.3), r=0.035, z=2)
    s.text(P(0, 0.0), r"$p,\ V$", z=11)
    # Kugel
    kugel(s, P(0, yk + r), r * 0.98, farbe=METALL, z=6)
    s.text(P(-r - wd - 0.25, yk + r), r"$m$", anker="w")
    # Auslenkung x und Querschnitt A
    s.hilfslinie([P(r + wd + 0.05, yk + r), P(r + wd + 0.75, yk + r)])
    s.pfeil(P(r + wd + 0.55, yk + r), P(r + wd + 0.55, yk + r + 0.8),
            farbe=TEXT, lw=0.6, klein=True)
    s.text(P(r + wd + 0.7, yk + r + 0.55), r"$x$", anker="e")
    s.text(P(r + wd + 0.85, yk + r), r"Ruhelage", anker="e")
    s.mass(P(-r, y0 + H + 0.25), P(r, y0 + H + 0.25), r"$A$", anker="n",
           hilfslinien=False)
    return s


def _reservoir(s, x0, y0, b, h, farbe, label):
    s.flaeche([P(x0, y0), P(x0 + b, y0), P(x0 + b, y0 + h), P(x0, y0 + h)],
              farbe=mische(farbe, (1, 1, 1), 0.82), kontur=farbe, lw=0.8,
              z=1)
    s.text(P(x0 + b / 2, y0 + h / 2), label, farbe=farbe, z=11)


def _maschine(s, m, r, label):
    s.flaeche(np.array([m + r * P(np.cos(t), np.sin(t))
                        for t in np.linspace(0, 2 * np.pi, 120)]),
              farbe=KOERPER_HELL, kontur=KONTUR, lw=0.8, z=2)
    s.text(m, label, z=11)


@abbildung("waermekraftmaschine")
def waermekraftmaschine():
    """Energiefluss einer Wärmekraftmaschine (a) und einer Wärmepumpe bzw.
    eines Kühlschranks (b) zwischen zwei Wärmereservoirs."""
    s = Skizze("waermekraftmaschine")
    b, h, r = 3.4, 0.9, 0.8
    for dx, wkm in ((0.0, True), (6.4, False)):
        _reservoir(s, dx, 4.0, b, h, KRAFT, r"$T_\mathrm{h}$")
        _reservoir(s, dx, 0.0, b, h, ORT, r"$T_\mathrm{k}$")
        m = P(dx + b / 2, 2.45)
        _maschine(s, m, r, "WKM" if wkm else "WP/KS")
        oben, unten = P(m[0], 4.0 - 0.08), P(m[0], h + 0.08)
        if wkm:
            s.pfeil(oben, m + P(0, r + 0.06), farbe=ENERGIE, lw=1.4)
            s.pfeil(m - P(0, r + 0.06), unten, farbe=ENERGIE, lw=1.4)
            s.pfeil(m + P(r + 0.06, 0), m + P(r + 1.15, 0), farbe=TEXT,
                    lw=1.4)
            s.text(P(m[0] + 0.2, (oben[1] + m[1] + r) / 2),
                   r"$Q_\mathrm{zu}$", anker="e", farbe=ENERGIE)
            s.text(P(m[0] + 0.2, (unten[1] + m[1] - r) / 2),
                   r"$Q_\mathrm{ab}$", anker="e", farbe=ENERGIE)
            s.text(m + P(r + 1.25, 0), r"$W$", anker="e")
            s.text(P(dx + b / 2, -0.45), r"(a) Wärmekraftmaschine",
                   anker="s")
        else:
            s.pfeil(m + P(0, r + 0.06), oben, farbe=ENERGIE, lw=1.4)
            s.pfeil(unten, m - P(0, r + 0.06), farbe=ENERGIE, lw=1.4)
            s.pfeil(m + P(r + 1.15, 0), m + P(r + 0.06, 0), farbe=TEXT,
                    lw=1.4)
            s.text(P(m[0] + 0.2, (oben[1] + m[1] + r) / 2),
                   r"$Q_\mathrm{ab}$", anker="e", farbe=ENERGIE)
            s.text(P(m[0] + 0.2, (unten[1] + m[1] - r) / 2),
                   r"$Q_\mathrm{zu}$", anker="e", farbe=ENERGIE)
            s.text(m + P(r + 1.25, 0), r"$W$", anker="e")
            s.text(P(dx + b / 2, -0.45), r"(b) Wärmepumpe, Kühlschrank",
                   anker="s")
    return s


def _kasten(s, x0, b, h, wd=0.12):
    """Thermisch isolierter Behälter (dicke Wand) von x0 bis x0 + b."""
    aussen = [P(x0 - wd, -wd), P(x0 + b + wd, -wd), P(x0 + b + wd, h + wd),
              P(x0 - wd, h + wd)]
    s.flaeche(aussen, farbe=METALL, kontur=METALL_DUNKEL, lw=0.6, z=1)
    s.flaeche([P(x0, 0), P(x0 + b, 0), P(x0 + b, h), P(x0, h)],
              farbe=(1, 1, 1), kontur=None, z=1.5)


@abbildung("freie-expansion")
def freie_expansion():
    """Freie Expansion: (a) Gas im Teilvolumen V_1 eines isolierten
    Behälters V_0, rechts Vakuum; (b) nach Öffnen der Trennwand füllt das
    Gas das ganze Volumen."""
    s = Skizze("freie-expansion")
    b, h = 4.2, 2.4
    gas = mische(ORT, (1, 1, 1), 0.86)
    teilchen = mische(ORT, (1, 1, 1), 0.25)
    rng = np.random.default_rng(11)
    for dx, nachher in ((0.0, False), (5.6, True)):
        _kasten(s, dx, b, h)
        xb = b if nachher else b / 2
        s.flaeche([P(dx, 0), P(dx + xb, 0), P(dx + xb, h), P(dx, h)],
                  farbe=gas, kontur=None, z=1.6)
        if not nachher:
            s.flaeche([P(dx + b / 2 - 0.05, 0), P(dx + b / 2 + 0.05, 0),
                       P(dx + b / 2 + 0.05, h), P(dx + b / 2 - 0.05, h)],
                      farbe=METALL_DUNKEL, kontur=None, z=3)
            s.text(P(dx + 3 * b / 4, h / 2), r"Vakuum", farbe=HILF)
            s.mass(P(dx, -0.8), P(dx + b / 2, -0.8), r"$V_1$", anker="n",
                   hilfslinien=False)
        n = 0
        while n < 26:
            q = P(rng.uniform(dx + 0.18, dx + xb - 0.18),
                  rng.uniform(0.18, h - 0.18))
            n += 1
            s.punkt(q, farbe=teilchen, r=0.05, z=4)
        s.mass(P(dx, -1.7), P(dx + b, -1.7), r"$V_0$", anker="n",
               hilfslinien=False)
        s.text(P(dx + b / 2, -2.4),
               r"(b) nachher" if nachher else r"(a) vorher", anker="n")
    return s
