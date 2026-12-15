"""Ebene Geometrie: alles wird berechnet statt von Hand platziert."""
import numpy as np


def P(x, y):
    return np.array([float(x), float(y)])


def laenge(v):
    return float(np.hypot(*v))


def einheit(v):
    v = np.asarray(v, float)
    return v / laenge(v)


def normal(v):
    """Linksnormale (90 Grad gegen den Uhrzeigersinn gedreht), normiert."""
    e = einheit(v)
    return np.array([-e[1], e[0]])


def richtung(winkel_grad):
    w = np.radians(winkel_grad)
    return np.array([np.cos(w), np.sin(w)])


def winkel(v):
    return float(np.degrees(np.arctan2(v[1], v[0])))


def drehe(v, winkel_grad, um=(0, 0)):
    w = np.radians(winkel_grad)
    c, s = np.cos(w), np.sin(w)
    v = np.asarray(v, float) - um
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]]) + um


def lotfuss(punkt, a, b):
    """Fusspunkt des Lots von ``punkt`` auf die Gerade durch a und b."""
    a, b, p = map(lambda x: np.asarray(x, float), (a, b, punkt))
    d = b - a
    t = np.dot(p - a, d) / np.dot(d, d)
    return a + t * d


def schnitt(a1, a2, b1, b2):
    """Schnittpunkt der Geraden a1a2 und b1b2."""
    a1, a2, b1, b2 = map(lambda x: np.asarray(x, float), (a1, a2, b1, b2))
    d1, d2 = a2 - a1, b2 - b1
    m = np.array([d1, -d2]).T
    t = np.linalg.solve(m, b1 - a1)
    return a1 + t[0] * d1


def ellipse(mitte, a, b, t0=0, t1=360, n=120, drehung=0):
    t = np.radians(np.linspace(t0, t1, n))
    pts = np.column_stack([a * np.cos(t), b * np.sin(t)])
    if drehung:
        pts = np.array([drehe(p, drehung) for p in pts])
    return pts + np.asarray(mitte, float)


def kreis(mitte, r, t0=0, t1=360, n=120):
    return ellipse(mitte, r, r, t0, t1, n)


def verdichte(pts, schritt=0.02):
    """Polygonzug fein abtasten (für die Kollisionsprüfung)."""
    pts = np.asarray(pts, float)
    out = [pts[0]]
    for a, b in zip(pts[:-1], pts[1:]):
        n = max(1, int(np.ceil(laenge(b - a) / schritt)))
        for k in range(1, n + 1):
            out.append(a + (b - a) * k / n)
    return np.array(out)


def bezier(p0, p1, p2, p3, n=200):
    """Kubische Bézierkurve, gleichmässig im Parameter abgetastet."""
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = map(lambda x: np.asarray(x, float), (p0, p1, p2, p3))
    return ((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 +
            3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3)


def bogenpunkt(pts, anteil):
    """Punkt und Tangente bei einem Anteil der Bogenlänge eines Polygonzugs."""
    pts = np.asarray(pts, float)
    seg = np.hypot(*np.diff(pts, axis=0).T)
    s = np.r_[0, np.cumsum(seg)]
    ziel = anteil * s[-1]
    k = int(np.clip(np.searchsorted(s, ziel) - 1, 0, len(seg) - 1))
    t = (ziel - s[k]) / seg[k] if seg[k] > 0 else 0
    p = pts[k] + t * (pts[k + 1] - pts[k])
    return p, einheit(pts[k + 1] - pts[k])


def bogenlaenge(pts):
    pts = np.asarray(pts, float)
    return float(np.hypot(*np.diff(pts, axis=0).T).sum())
