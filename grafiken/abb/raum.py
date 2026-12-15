"""Räumliche Körper mit echter Parallelprojektion.

Koordinaten: x nach rechts, y in die Tiefe (vom Betrachter weg), z nach oben.
Der Betrachter blickt unter dem Höhenwinkel ``el`` von vorne oben auf die
Szene. Ein waagrechter Kreis erscheint als Ellipse mit dem Achsenverhältnis
sin(el); sichtbare und verdeckte Kanten werden exakt bestimmt.
"""
import numpy as np

from . import geo
from .stil import (KONTUR, KOERPER_DUNKEL, KOERPER_HELL, LW_HILF, LW_KONTUR,
                   STRICH_VERDECKT, mische)

# Licht von links oben vorne
_L = np.array([-0.55, -0.6, 0.6])
_L = _L / np.linalg.norm(_L)


class Ansicht:
    """Parallelprojektion 3D -> 2D (cm).

    ``art="oben"``: senkrechte Parallelprojektion, Blick unter dem
    Höhenwinkel ``el`` von vorne oben (für Drehkörper).
    ``art="kavalier"``: Schrägbild, die x-z-Ebene erscheint unverzerrt
    (Winkel und Längen in der Zeichenebene bleiben wahr), die Tiefe y wird
    um den Faktor ``k`` verkürzt unter dem Winkel ``psi`` gezeichnet.
    """

    def __init__(self, el=20.0, ursprung=(0.0, 0.0), art="oben", k=0.45,
                 psi=35.0, az=0.0):
        self.el = np.radians(el)
        self.u = np.asarray(ursprung, float)
        self.art = art
        if art == "oben":
            ce, se = np.cos(self.el), np.sin(self.el)
            a = np.radians(az)
            Rz = np.array([[np.cos(a), np.sin(a), 0],
                           [-np.sin(a), np.cos(a), 0], [0, 0, 1.0]])
            self.M = np.array([[1.0, 0, 0], [0, se, ce]]) @ Rz
        else:
            ps = np.radians(psi)
            self.M = np.array([[1.0, k * np.cos(ps), 0],
                               [0, k * np.sin(ps), 1.0]])

    def p(self, x, y, z):
        return self.u + self.M @ np.array([x, y, z], float)

    def blickrichtung(self):
        """Richtung der Projektionsstrahlen (in die Szene hinein)."""
        d = np.cross(self.M[0], self.M[1])
        d = d / np.linalg.norm(d)
        if d[1] < 0:
            d = -d
        return d

    def kreis(self, mitte_z, r, t0=0, t1=360, n=120, mx=0.0, my=0.0):
        t = np.radians(np.linspace(t0, t1, n))
        return np.array([self.p(mx + r * np.cos(a), my + r * np.sin(a),
                                mitte_z) for a in t])

    @staticmethod
    def helligkeit(normale, hell=KOERPER_HELL, dunkel=KOERPER_DUNKEL,
                   umgebung=0.25):
        n = np.asarray(normale, float)
        n = n / np.linalg.norm(n)
        k = max(0.0, float(n @ _L))
        t = 1 - (umgebung + (1 - umgebung) * k)
        return mische(hell, dunkel, min(max(t, 0), 1))


def kegel(sk, ans, R, h, z0=0.0, hell=KOERPER_HELL, dunkel=KOERPER_DUNKEL,
          n=90, kontur=KONTUR, z=1, verdeckt=True):
    """Gerader Kreiskegel (Spitze oben). Gibt die Tangentenwinkel zurück."""
    H = h * np.cos(ans.el)
    b = R * np.sin(ans.el)
    ts = np.arcsin(min(b / H, 1.0))
    t1, t2 = np.pi - ts, 2 * np.pi + ts          # sichtbarer Bereich (vorne)
    spitze = ans.p(0, 0, z0 + h)
    ws = np.linspace(t1, t2, n + 1)
    for a, c in zip(ws[:-1], ws[1:]):
        m = (a + c) / 2
        nrm = np.array([h * np.cos(m), h * np.sin(m), R])
        farbe = Ansicht.helligkeit(nrm, hell, dunkel)
        poly = [spitze, ans.p(R * np.cos(a), R * np.sin(a), z0),
                ans.p(R * np.cos(c), R * np.sin(c), z0)]
        sk.flaeche(poly, farbe=farbe, kontur=None, z=z)
        sk.ax.patches[-1].set_edgecolor(farbe)
        sk.ax.patches[-1].set_linewidth(0.25)
    links = ans.p(R * np.cos(t1), R * np.sin(t1), z0)
    rechts = ans.p(R * np.cos(t2), R * np.sin(t2), z0)
    vorne = ans.kreis(z0, R, np.degrees(t1), np.degrees(t2))
    sk.linie(np.vstack([[spitze], [links]]), farbe=kontur, z=z + 1)
    sk.linie(np.vstack([[spitze], [rechts]]), farbe=kontur, z=z + 1)
    sk.linie(vorne, farbe=kontur, z=z + 1)
    if verdeckt:
        hinten = ans.kreis(z0, R, np.degrees(t2) - 360, np.degrees(t1))
        sk.linie(hinten, farbe=kontur, lw=LW_HILF + 0.1,
                 strich=STRICH_VERDECKT, z=z + 1, kappe="butt")
    return t1, t2


def zylinder(sk, ans, R, h, z0=0.0, hell=KOERPER_HELL, dunkel=KOERPER_DUNKEL,
             deckel=None, n=90, kontur=KONTUR, z=1, verdeckt=False):
    """Senkrechter Kreiszylinder von z0 bis z0 + h."""
    ws = np.linspace(np.pi, 2 * np.pi, n + 1)
    for a, c in zip(ws[:-1], ws[1:]):
        m = (a + c) / 2
        farbe = Ansicht.helligkeit([np.cos(m), np.sin(m), 0], hell, dunkel,
                                   umgebung=0.35)
        poly = [ans.p(R * np.cos(a), R * np.sin(a), z0),
                ans.p(R * np.cos(c), R * np.sin(c), z0),
                ans.p(R * np.cos(c), R * np.sin(c), z0 + h),
                ans.p(R * np.cos(a), R * np.sin(a), z0 + h)]
        sk.flaeche(poly, farbe=farbe, kontur=None, z=z)
        sk.ax.patches[-1].set_edgecolor(farbe)
        sk.ax.patches[-1].set_linewidth(0.25)
    oben = ans.kreis(z0 + h, R, 0, 360)
    deck = deckel if deckel is not None else mische(hell, KOERPER_HELL, 0.5)
    sk.verlauf(oben, c1=mische(deck, (1, 1, 1), 0.35), c2=deck,
               richtung=(1, -0.6), kontur=kontur, z=z + 0.6, n=36)
    sk.linie(ans.kreis(z0, R, 180, 360), farbe=kontur, z=z + 1)
    for s in (-1, 1):
        sk.linie([ans.p(s * R, 0, z0), ans.p(s * R, 0, z0 + h)],
                 farbe=kontur, z=z + 1)
    if verdeckt:
        sk.linie(ans.kreis(z0, R, 0, 180), farbe=kontur, lw=LW_HILF + 0.1,
                 strich=STRICH_VERDECKT, z=z + 1, kappe="butt")


def kegelstumpf_band(sk, ans, R0, h, za, zb, farbe, kontur, z=3, n=60,
                     alpha=1.0):
    """Mantelband eines Kegels (Spitze bei h) zwischen den Höhen za < zb,
    leicht abgedunkelt nach Lichteinfall."""
    ra, rb = R0 * (1 - za / h), R0 * (1 - zb / h)
    ws = np.linspace(np.pi, 2 * np.pi, n + 1)
    for a, c in zip(ws[:-1], ws[1:]):
        m = (a + c) / 2
        nrm = np.array([h * np.cos(m), h * np.sin(m), R0])
        f = Ansicht.helligkeit(nrm, mische(farbe, (1, 1, 1), 0.45),
                               mische(farbe, (0, 0, 0), 0.25))
        poly = [ans.p(ra * np.cos(a), ra * np.sin(a), za),
                ans.p(ra * np.cos(c), ra * np.sin(c), za),
                ans.p(rb * np.cos(c), rb * np.sin(c), zb),
                ans.p(rb * np.cos(a), rb * np.sin(a), zb)]
        sk.flaeche(poly, farbe=f, kontur=None, z=z, alpha=alpha)
        sk.ax.patches[-1].set_edgecolor(f)
        sk.ax.patches[-1].set_linewidth(0.25)
    return ra, rb
