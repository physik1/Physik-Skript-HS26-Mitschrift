"""Abbildungen Kapitel 1 (Einführung)."""
import numpy as np

from abb import Skizze, abbildung, geo
from abb.stil import (GESCHW, HILF, KOERPER, KOERPER_DUNKEL, KOERPER_HELL,
                      KONTUR, KRAFT, TEXT, mische)

P = geo.P


@abbildung("luftwiderstand")
def luftwiderstand():
    """Fallschirmspringer in Bauchlage (Seitenansicht). Die Querschnitts-
    fläche A ist die Projektion des Körpers auf eine Ebene senkrecht zu v."""
    s = Skizze("luftwiderstand")
    from abb.figur import figur
    pb = dict(rumpf=0, oberarm_v=62, unterarm_v=12, oberarm_h=70,
              unterarm_h=20, oberschenkel_v=186, unterschenkel_v=128,
              oberschenkel_h=180, unterschenkel_h=122, fuss_v=160,
              fuss_h=155)
    g = figur(s, P(-0.35, 2.0), pb, H=2.5, z=3)
    umriss = g["umriss"]
    # Projektion senkrecht zu v auf die Ebene darunter
    x0, x1 = umriss[:, 0].min(), umriss[:, 0].max()
    yA = -0.05
    for x in (x0, x1):
        s.hilfslinie([P(x, umriss[np.argmin(abs(umriss[:, 0] - x)), 1]),
                      P(x, yA)], z=2)
    s.flaeche([P(x0, yA - 0.05), P(x1, yA - 0.05), P(x1, yA + 0.05),
               P(x0, yA + 0.05)], farbe=mische(KOERPER, KOERPER_DUNKEL, 0.5),
              kontur=KONTUR, lw=0.6, z=3)
    s.linie([P(x0 - 0.5, yA), P(x0, yA)], farbe=HILF, lw=0.5, z=2)
    s.linie([P(x1, yA), P(x1 + 0.5, yA)], farbe=HILF, lw=0.5, z=2)
    s.text(P((x0 + x1) / 2, yA - 0.16), r"Querschnittsfläche $A$",
           anker="s", farbe=TEXT)
    # Kräfte im Schwerpunkt, Geschwindigkeit daneben
    S = g["S"]
    s.pfeil(S, S + P(0, 1.3), farbe=KRAFT, label=r"$\vec F_\tx{Luft}$",
            z=7)
    s.pfeil(S, S + P(0, -1.3), farbe=KRAFT, label=r"$\vec F_G$",
            wo="mitte-r", z=7)
    s.punkt(S, r=0.045, z=8)
    V = P(x1 + 0.5, 2.5)
    s.pfeil(V, V + P(0, -1.1), farbe=GESCHW, label=r"$\vec v$", wo="mitte",
            z=7)
    return s
