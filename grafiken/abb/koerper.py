"""Flache Körper-Bausteine (Vektorstil mit dezentem Verlauf)."""
import numpy as np

from . import geo
from .stil import (KOERPER, KOERPER_DUNKEL, KOERPER_HELL, KONTUR, LW_KONTUR,
                   mische)

P = geo.P


def klotz(s, unten_mitte, b, h, winkel=0.0, c1=None, c2=None, z=3,
          kontur=KONTUR):
    """Quader (Seitenansicht) mit Mitte der Unterkante ``unten_mitte``,
    um ``winkel`` (Grad) gedreht. Gibt (Ecken, Schwerpunkt, t, n) zurück:
    t entlang der Unterkante, n aus der Auflage heraus."""
    t = geo.richtung(winkel)
    n = P(-t[1], t[0])
    u = np.asarray(unten_mitte, float)
    ecken = [u - b / 2 * t, u + b / 2 * t, u + b / 2 * t + h * n,
             u - b / 2 * t + h * n]
    s.verlauf(ecken, c1=c1 or mische(KOERPER, (1, 1, 1), 0.25),
              c2=c2 or KOERPER_DUNKEL, richtung=0.35 * t - n, z=z,
              kontur=kontur)
    return np.array(ecken), u + h / 2 * n, t, n


def kugel(s, mitte, r, farbe=KOERPER, z=3, kontur=KONTUR, lw=LW_KONTUR):
    """Kreisscheibe mit Licht von links oben."""
    pts = geo.kreis(mitte, r, 0, 360, 90)
    s.verlauf(pts, c1=mische(farbe, (1, 1, 1), 0.55),
              c2=mische(farbe, (0, 0, 0), 0.22), richtung=(1, -1.2), z=z,
              kontur=kontur, lw=lw)


def wand(s, p, q, seite=-1, **kw):
    """Schraffierte Wand oder Decke (wie ``boden``)."""
    return s.boden(p, q, seite=seite, **kw)


def flaeche_hell(farbe, t=0.82):
    return mische(farbe, (1, 1, 1), t)


__all__ = ["klotz", "kugel", "wand", "flaeche_hell", "KOERPER_HELL"]
