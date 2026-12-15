"""Funktionsgraphen in Zentimetern (flacher Stil)."""
import numpy as np

from .geo import P
from .stil import LW_ACHSE, TEXT


class Graph:
    """Funktionsgraph in Zentimetern: Datenkoordinaten -> cm."""

    def __init__(self, s, x0, sx, sy, ursprung=P(0, 0)):
        self.s, self.sx, self.sy = s, sx, sy
        self.o = ursprung - P(x0 * sx, 0)

    def __call__(self, x, y):
        return self.o + P(x * self.sx, y * self.sy)

    def kurve(self, x, y, **kw):
        pts = np.column_stack([self.o[0] + np.asarray(x) * self.sx,
                               self.o[1] + np.asarray(y) * self.sy])
        self.s.linie(pts, **kw)

    def achsen(self, xa, xe, ya, ye, xlabel, ylabel):
        s = self.s
        s.pfeil(self(xa, 0), self(xe, 0), farbe=TEXT, lw=LW_ACHSE,
                klein=True, label=xlabel, z=4)
        s.pfeil(self(0, ya), self(0, ye), farbe=TEXT, lw=LW_ACHSE,
                klein=True, label=ylabel, z=4)
