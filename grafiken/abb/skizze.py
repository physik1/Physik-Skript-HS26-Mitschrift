"""Skizze: Zeichenfläche in Zentimetern mit einheitlichen Bausteinen.

Jede Methode registriert die gezeichneten Striche, damit ``speichern``
prüfen kann, ob Beschriftungen Linien oder andere Beschriftungen berühren.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, PathPatch
from matplotlib.path import Path as MPath

from . import geo
from .stil import (ABSTAND_LABEL, BODEN, HILF, KONTUR, KOERPER, KOERPER_DUNKEL,
                   KOERPER_HELL, LW_ACHSE, LW_HILF, LW_KONTUR, LW_MASS,
                   LW_VEKTOR, SCHWARZ, SPITZE_B, SPITZE_KLEIN_B,
                   SPITZE_KLEIN_L, SPITZE_L, STRICH_HILF, TEXT, mische)

AUSGABE = Path(__file__).resolve().parents[2] / "abbildungen" / "pdf"
PT = 2.54 / 72  # 1 pt in cm

# Anker -> (ha, va) für Beschriftungen
_ANKER = {
    "c": ("center", "center"), "n": ("center", "bottom"),
    "s": ("center", "top"), "e": ("left", "center"), "w": ("right", "center"),
    "ne": ("left", "bottom"), "nw": ("right", "bottom"),
    "se": ("left", "top"), "sw": ("right", "top"),
}


def anker_fuer(richtung):
    """Anker so wählen, dass Text in ``richtung`` vom Punkt weg liegt."""
    w = geo.winkel(richtung) % 360
    sektoren = ["e", "ne", "n", "nw", "w", "sw", "s", "se"]
    return sektoren[int(((w + 22.5) % 360) // 45)]


class Skizze:
    def __init__(self, name, rand=0.12):
        self.name = name
        self.rand = rand
        self.fig = plt.figure(figsize=(4, 4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_axis_off()
        self.striche = []     # (Punkte, Besitzer)
        self.texte = []       # (Text-Artist, Besitzer, Punkt)
        self.punkte = []      # alle Geometriepunkte (für die Ausdehnung)
        self.flaechen = []    # (Polygon, Besitzer) gefüllter Flächen
        self.marken = []      # Punktmarken (Kreispolygone)
        self.sperren = []     # Sperrflächen (z. B. Bodenschraffur)
        self.fuehrer = set()  # Besitzer mit Führungs- oder Hilfslinien
        self.ignoriere = set()
        self.platzieren = False   # keine automatische Verschiebung
        self.achsen = {}      # Text -> erlaubte Verschiebungsrichtung

    # ------------------------------------------------------------------
    # Grundelemente
    # ------------------------------------------------------------------
    def _merke(self, pts, besitzer=None, strich=True, flaeche=False):
        pts = np.asarray(pts, float)
        if flaeche and besitzer is None:
            besitzer = object()   # Kontur gehört zur Fläche
        self.punkte.append(pts)
        if strich:
            self.striche.append((geo.verdichte(pts), besitzer))
        if flaeche:
            self.flaechen.append((pts, besitzer))

    def linie(self, pts, farbe=SCHWARZ, lw=LW_KONTUR, strich=None, z=3,
              besitzer=None, alpha=1, kappe="round"):
        pts = np.asarray(pts, float)
        ls = strich if strich is not None else "-"
        self.ax.plot(pts[:, 0], pts[:, 1], color=farbe, lw=lw, ls=ls,
                     zorder=z, solid_capstyle=kappe, alpha=alpha,
                     dash_capstyle="butt")
        if besitzer is not None:
            self.fuehrer.add(id(besitzer))
        self._merke(pts, besitzer)

    def hilfslinie(self, pts, z=2, besitzer=None, farbe=HILF):
        self.linie(pts, farbe=farbe, lw=LW_HILF, strich=STRICH_HILF, z=z,
                   besitzer=besitzer, kappe="butt")

    def flaeche(self, pts, farbe=KOERPER, kontur=KONTUR, lw=LW_KONTUR, z=1,
                alpha=1, besitzer=None):
        pts = np.asarray(pts, float)
        self.ax.add_patch(Polygon(pts, closed=True, fc=farbe,
                                  ec=kontur if kontur is not None else "none",
                                  lw=lw if kontur is not None else 0,
                                  zorder=z, alpha=alpha, joinstyle="round"))
        self._merke(np.vstack([pts, pts[:1]]), besitzer,
                    strich=kontur is not None, flaeche=True)

    def verlauf(self, pts, c1=KOERPER_HELL, c2=KOERPER_DUNKEL, richtung=(1, 0),
                n=48, z=1, kontur=KONTUR, lw=LW_KONTUR, besitzer=None):
        """Fläche mit linearem Farbverlauf (vektoriell, als Streifen)."""
        pts = np.asarray(pts, float)
        clip = Polygon(pts, closed=True, fc="none", ec="none",
                       transform=self.ax.transData)
        self.ax.add_patch(clip)
        d = geo.einheit(richtung)
        nrm = np.array([-d[1], d[0]])
        proj = pts @ d
        quer = pts @ nrm
        lo, hi = proj.min(), proj.max()
        qlo, qhi = quer.min() - 1, quer.max() + 1
        breite = (hi - lo) / n
        for k in range(n):
            a = lo + k * breite
            b = a + breite * 1.08 + 1e-3
            ecken = [a * d + qlo * nrm, b * d + qlo * nrm,
                     b * d + qhi * nrm, a * d + qhi * nrm]
            t = (k + 0.5) / n
            p = Polygon(ecken, closed=True, fc=mische(c1, c2, t), ec="none",
                        lw=0, zorder=z)
            p.set_clip_path(clip)
            self.ax.add_patch(p)
        if kontur is not None:
            self.ax.add_patch(Polygon(pts, closed=True, fc="none", ec=kontur,
                                      lw=lw, zorder=z + 0.5,
                                      joinstyle="round"))
        self._merke(np.vstack([pts, pts[:1]]), besitzer,
                    strich=kontur is not None, flaeche=True)

    def bild(self, rgba, extent, z=0.5):
        """Gerendertes Rasterbild (RGBA) im Bereich extent = (x0, x1, y0, y1)."""
        self.ax.imshow(rgba, extent=extent, zorder=z, interpolation="bilinear",
                       origin="upper", aspect="auto")
        x0, x1, y0, y1 = extent
        self.punkte.append(np.array([[x0, y0], [x1, y1]]))

    def punkt(self, p, farbe=SCHWARZ, r=0.045, z=8, rand=None):
        kreis = geo.kreis(p, r, n=40)
        self.ax.add_patch(Polygon(kreis, closed=True, fc=farbe,
                                  ec=rand if rand else "none",
                                  lw=0.6 if rand else 0, zorder=z))
        self.punkte.append(kreis)
        self.marken.append(kreis)

    # ------------------------------------------------------------------
    # Pfeile
    # ------------------------------------------------------------------
    def _spitze(self, tip, d, L, B, farbe, z):
        nrm = np.array([-d[1], d[0]])
        ecken = [tip, tip - L * d + B / 2 * nrm, tip - 0.72 * L * d,
                 tip - L * d - B / 2 * nrm]
        self.ax.add_patch(Polygon(ecken, closed=True, fc=farbe, ec=farbe,
                                  lw=0.3, zorder=z, joinstyle="miter"))
        return np.array(ecken)

    def pfeil(self, p, q, farbe=KONTUR, lw=LW_VEKTOR, z=6, label=None,
              wo="ende", anker=None, abstand=0.1, besitzer=None,
              klein=False, beide=False, strich=None):
        """Vektorpfeil von p nach q (Spitze bei q).

        ``wo``: "ende" (hinter der Spitze), "mitte" (seitlich, links in
        Pfeilrichtung), "mitte-r" (rechts), "start" (vor dem Fuss).
        """
        p, q = np.asarray(p, float), np.asarray(q, float)
        d = geo.einheit(q - p)
        L, B = (SPITZE_KLEIN_L, SPITZE_KLEIN_B) if klein else (SPITZE_L,
                                                              SPITZE_B)
        L, B = L * (lw / LW_VEKTOR) ** 0.35, B * (lw / LW_VEKTOR) ** 0.35
        a = p + (0.6 * L * d if beide else 0)
        b = q - 0.6 * L * d
        self.ax.plot([a[0], b[0]], [a[1], b[1]], color=farbe, lw=lw,
                     zorder=z, solid_capstyle="butt",
                     ls=strich if strich else "-")
        ecken = self._spitze(q, d, L, B, farbe, z)
        pts = [p, q]
        if beide:
            self._spitze(p, -d, L, B, farbe, z)
        besitzer = besitzer if besitzer is not None else object()
        self._merke(np.array(pts), besitzer)
        self._merke(np.vstack([ecken, ecken[:1]]), besitzer)
        if label:
            if wo == "ende":
                pos = q + abstand * d
                anker = anker or anker_fuer(d)
            elif wo == "start":
                pos = p - abstand * d
                anker = anker or anker_fuer(-d)
            else:
                n = np.array([-d[1], d[0]])
                if wo == "mitte-r":
                    n = -n
                pos = (p + q) / 2 + abstand * n
                anker = anker or anker_fuer(n)
            self.text(pos, label, anker=anker, farbe=farbe, besitzer=besitzer)
        return besitzer

    def drehpfeil(self, mitte, r, a0, a1, farbe=KONTUR, lw=LW_VEKTOR, z=6,
                  label=None, label_winkel=None, abstand=0.12, ry=None,
                  besitzer=None, klein=True):
        """Kreis- oder Ellipsenbogen von a0 nach a1 (Grad) mit Spitze bei a1."""
        ry = r if ry is None else ry
        pts = geo.ellipse(mitte, r, ry, a0, a1, n=80)
        L = SPITZE_KLEIN_L if klein else SPITZE_L
        B = SPITZE_KLEIN_B if klein else SPITZE_B
        # Bogen so weit kürzen, dass die Spitze tangential ansetzt
        bog = np.cumsum(np.r_[0, np.hypot(*np.diff(pts, axis=0).T)])
        rest = bog[-1] - bog
        k = np.searchsorted(-rest, -0.75 * L)
        k = max(2, min(k, len(pts) - 1))
        self.ax.plot(pts[:k, 0], pts[:k, 1], color=farbe, lw=lw, zorder=z,
                     solid_capstyle="butt")
        tip = pts[-1]
        d = geo.einheit(tip - pts[k - 1])
        ecken = self._spitze(tip, d, L, B, farbe, z)
        besitzer = besitzer if besitzer is not None else object()
        self._merke(pts, besitzer)
        self._merke(np.vstack([ecken, ecken[:1]]), besitzer)
        if label:
            w = label_winkel if label_winkel is not None else (a0 + a1) / 2
            rw = np.radians(w)
            pos = np.asarray(mitte) + np.array([(r + abstand) * np.cos(rw),
                                                (ry + abstand) * np.sin(rw)])
            self.text(pos, label, anker=anker_fuer(geo.richtung(w)),
                      farbe=farbe, besitzer=besitzer)
        return besitzer

    # ------------------------------------------------------------------
    # Bemassung, Winkel, Boden
    # ------------------------------------------------------------------
    def mass(self, p, q, label, versatz=0.0, anker=None, hilfslinien=True,
             abstand=0.08, ueberstand=0.12, z=4):
        """Masspfeil parallel zu pq, um ``versatz`` (cm, links von p->q)
        verschoben, mit Hilfslinien von den Messpunkten."""
        p, q = np.asarray(p, float), np.asarray(q, float)
        n = geo.normal(q - p)
        a, b = p + versatz * n, q + versatz * n
        bes = object()
        if hilfslinien and abs(versatz) > 1e-6:
            s = np.sign(versatz)
            for m, e in ((p, a), (q, b)):
                start = m + s * 0.06 * n
                self.linie([start, e + s * ueberstand * n], farbe=HILF,
                           lw=LW_MASS, z=z, besitzer=bes, kappe="butt")
        self.pfeil(a, b, farbe=TEXT, lw=LW_MASS, klein=True, beide=True,
                   z=z, besitzer=bes)
        if label:
            s = np.sign(versatz) if versatz else 1
            if anker:
                # Versatz in Richtung des Ankers, damit die Schrift nie auf
                # dem Masspfeil liegt
                d = {"e": (1, 0), "w": (-1, 0), "n": (0, 1), "s": (0, -1),
                     "ne": (1, 1), "nw": (-1, 1), "se": (1, -1),
                     "sw": (-1, -1)}[anker]
                d = np.asarray(d, float) / np.hypot(*d)
            else:
                d = s * n
            pos = (a + b) / 2 + abstand * d
            self.text(pos, label, anker=anker or anker_fuer(d),
                      besitzer=bes)
        return bes

    def winkelbogen(self, scheitel, w0, w1, r=0.6, label=None, farbe=TEXT,
                    lw=LW_MASS, abstand=0.1, pfeil=False, label_r=None):
        """Winkel zwischen den Richtungen w0 und w1 (Grad, gegen den
        Uhrzeigersinn) am ``scheitel`` markieren."""
        bes = object()
        delta = (w1 - w0 + 180) % 360 - 180   # kürzerer Bogen
        if abs(delta) < 1e-9:
            delta = w1 - w0
        w1 = w0 + delta
        if pfeil:
            self.drehpfeil(scheitel, r, w0, w1, farbe=farbe, lw=lw,
                           besitzer=bes)
        else:
            pts = geo.kreis(scheitel, r, w0, w1, n=60)
            self.linie(pts, farbe=farbe, lw=lw, besitzer=bes, kappe="butt")
        if label:
            wm = np.radians((w0 + w1) / 2)
            rl = label_r if label_r is not None else r + abstand
            pos = np.asarray(scheitel) + rl * np.array([np.cos(wm),
                                                        np.sin(wm)])
            t = self.text(pos, label, anker="c" if label_r is not None else
                          anker_fuer(geo.richtung(np.degrees(wm))),
                          farbe=farbe, besitzer=bes)
            self.achsen[id(t)] = np.array([np.cos(wm), np.sin(wm)])
        return bes

    def rechter_winkel(self, scheitel, d1, d2, s=0.2, farbe=TEXT):
        e1, e2 = geo.einheit(d1), geo.einheit(d2)
        sch = np.asarray(scheitel, float)
        self.linie([sch + s * e1, sch + s * (e1 + e2), sch + s * e2],
                   farbe=farbe, lw=LW_MASS, z=4, besitzer=object(),
                   kappe="butt")
        self.punkt(sch + 0.5 * s * (e1 + e2), farbe=farbe, r=0.018)

    def boden(self, p, q, tiefe=0.2, abstand=0.13, seite=-1, z=2):
        """Schraffierte Unterlage unter der Strecke pq (seite = -1: rechts
        von p->q, also unten bei waagrechtem Boden von links nach rechts)."""
        p, q = np.asarray(p, float), np.asarray(q, float)
        d = geo.einheit(q - p)
        n = seite * np.array([-d[1], d[0]])
        bes = object()
        L = geo.laenge(q - p)
        k = int(L / abstand)
        schraeg = geo.einheit(n + 0.9 * (-d))  # 45-Grad-Schraffur
        segs = []
        for i in range(1, k + 1):
            a = p + i * abstand * d
            b = a + tiefe * schraeg * np.sqrt(2) / 1.27
            segs.append((a, b))
        for a, b in segs:
            self.ax.plot([a[0], b[0]], [a[1], b[1]], color=BODEN, lw=0.45,
                         zorder=z, solid_capstyle="butt")
        self.ax.plot([p[0], q[0]], [p[1], q[1]], color=KONTUR, lw=LW_KONTUR,
                     zorder=z + 0.5, solid_capstyle="butt")
        self._merke([p, q], bes)
        self.punkte.append(np.array([p + tiefe * n, q + tiefe * n]))
        self.sperren.append(np.array([p, q, q + 1.05 * tiefe * n,
                                      p + 1.05 * tiefe * n, p]))
        return bes

    def feder(self, p, q, windungen=8, breite=0.28, vorlauf=0.25,
              farbe=KONTUR, lw=LW_KONTUR, z=4):
        p, q = np.asarray(p, float), np.asarray(q, float)
        d = geo.einheit(q - p)
        n = np.array([-d[1], d[0]])
        L = geo.laenge(q - p)
        a = p + vorlauf * d
        b = q - vorlauf * d
        m = 2 * windungen
        pts = [p, a]
        for k in range(1, m + 1):
            t = (k - 0.5) / m
            s = 1 if k % 2 else -1
            pts.append(a + t * (b - a) + s * breite / 2 * n)
        pts += [b, q]
        self.linie(pts, farbe=farbe, lw=lw, z=z)

    # ------------------------------------------------------------------
    # Text
    # ------------------------------------------------------------------
    def text(self, p, tex, anker="c", farbe=TEXT, besitzer=None, z=10,
             groesse=None, pruefen=True, halo=False):
        """Beschriftung. ``halo``: heller Rand um die Schrift, für
        Beschriftungen, die bewusst auf feinen Linien stehen (z. B. in
        einem Rad mit Speichen); diese bleiben an ihrem Platz."""
        ha, va = _ANKER[anker]
        p = np.asarray(p, float)
        t = self.ax.text(p[0], p[1], tex, ha=ha, va=va, color=farbe,
                         zorder=z, fontsize=groesse)
        if halo:
            from matplotlib import patheffects
            t.set_path_effects([patheffects.withStroke(
                linewidth=3, foreground=(1, 1, 1, 0.85))])
            t.set_gid("fest")
        if pruefen:
            self.texte.append((t, besitzer, p))
        return t

    # ------------------------------------------------------------------
    # Ausgabe und Prüfung
    # ------------------------------------------------------------------
    def _grenzen(self, mit_text=True):
        alle = np.vstack(self.punkte)
        x0, y0 = alle.min(axis=0)
        x1, y1 = alle.max(axis=0)
        if mit_text:
            for t, _, _ in self.texte:
                bb = self._textbox(t)
                x0, y0 = min(x0, bb[0]), min(y0, bb[1])
                x1, y1 = max(x1, bb[2]), max(y1, bb[3])
        return x0, y0, x1, y1

    def _setze(self, x0, y0, x1, y1):
        r = self.rand
        self.ax.set_xlim(x0 - r, x1 + r)
        self.ax.set_ylim(y0 - r, y1 + r)
        self.fig.set_size_inches((x1 - x0 + 2 * r) / 2.54,
                                 (y1 - y0 + 2 * r) / 2.54)

    def _textbox(self, t):
        ren = self.fig._get_renderer()
        bb = t.get_window_extent(renderer=ren)
        inv = self.ax.transData.inverted()
        (a, b), (c, d) = inv.transform([[bb.x0, bb.y0], [bb.x1, bb.y1]])
        return np.array([a, b, c, d])

    # Abstände (cm) für Platzierung und Prüfung
    M_LINIE = 0.075   # Beschriftung - fremde Linie
    M_EIGEN = 0.045   # Beschriftung - eigener Pfeil
    M_RAND = 0.06     # Beschriftung - Flächenrand
    M_MARKE = 0.04    # Beschriftung - Punktmarke
    M_TEXT = 0.05     # Beschriftung - Beschriftung

    def _hindernisse(self):
        P, B = [], []
        for pts, bes in self.striche:
            P.append(pts)
            B.append(np.full(len(pts), id(bes) if bes is not None else 0))
        self._P = np.vstack(P) if P else np.zeros((0, 2))
        self._B = np.concatenate(B) if B else np.zeros(0, int)
        R = [geo.verdichte(pts) for pts, _ in self.flaechen]
        self._R = np.vstack(R) if R else np.zeros((0, 2))
        self._RI = (np.concatenate([np.full(len(r), j) for j, r in
                                    enumerate(R)]) if R else np.zeros(0, int))
        self._K = (np.vstack(self.marken) if self.marken
                   else np.zeros((0, 2)))
        self._pfade = ([MPath(pts) for pts, _ in self.flaechen] +
                       [MPath(pts) for pts in self.sperren])
        self._hart = [False] * len(self.flaechen) + [True] * len(self.sperren)

    @staticmethod
    def _zaehle(P, boxen, m):
        """Anzahl Punkte P in jeder (um m vergrösserten) Box, vektoriell."""
        if len(P) == 0:
            return np.zeros(len(boxen))
        x, y = P[:, 0][None, :], P[:, 1][None, :]
        innen = ((x > boxen[:, 0:1] - m) & (x < boxen[:, 2:3] + m) &
                 (y > boxen[:, 1:2] - m) & (y < boxen[:, 3:4] + m))
        return innen.sum(axis=1)

    def _kosten(self, i, boxen, alle):
        """Kosten der Kandidatenboxen (K,4) für Text i; ``alle`` sind die
        aktuellen Boxen aller Texte."""
        t, bes, p0 = self.texte[i]
        eig = id(bes) if bes is not None else -1
        fremd = self._B != eig
        for (_, fb), h in zip(self.flaechen, self._heim[i]):
            if h is not None:   # Kontur der eigenen Fläche: s. Ränder
                fremd &= self._B != id(fb)
        k = self._zaehle(self._P[fremd], boxen, self.M_LINIE)
        k = k + self._zaehle(self._P[~fremd], boxen, self.M_EIGEN)
        # Ränder; der Rand der Fläche, in der die Beschriftung steht, nur
        # mit kleinem Abstand
        heim = np.array([h is not None for h in
                         self._heim[i][:len(self.flaechen)]], bool)
        eigen = heim[self._RI] if len(self._RI) else np.zeros(0, bool)
        k = k + self._zaehle(self._R[~eigen], boxen, self.M_RAND)
        k = k + self._zaehle(self._R[eigen], boxen, 0.02)
        k = k + self._zaehle(self._K, boxen, self.M_MARKE)
        # Flächeninneres: nicht in fremde Flächen hinein; die eigene
        # Fläche ganz oder gar nicht verlassen (ganz verlassen kostet 6)
        flach = self._proben(boxen).reshape(-1, 2)
        for pf, heim in zip(self._pfade, self._heim[i]):
            drin = pf.contains_points(flach).reshape(len(boxen), 9).sum(axis=1)
            if heim is None:
                k = k + 3 * drin
            else:
                aus = 9 - drin
                k = k + np.where(aus == 9, 6,
                                 3 * np.maximum(0, aus - heim))
        m = self.M_TEXT
        for j, b2 in enumerate(alle):
            if j == i:
                continue
            ueber = ((boxen[:, 0] < b2[2] + m) & (b2[0] < boxen[:, 2] + m) &
                     (boxen[:, 1] < b2[3] + m) & (b2[1] < boxen[:, 3] + m))
            k = k + 40 * ueber
        return k

    @staticmethod
    def _proben(boxen):
        mx = (boxen[:, 0] + boxen[:, 2]) / 2
        my = (boxen[:, 1] + boxen[:, 3]) / 2
        return np.stack([np.column_stack([u, v]) for u in
                         (boxen[:, 0], mx, boxen[:, 2]) for v in
                         (boxen[:, 1], my, boxen[:, 3])], axis=1)

    def _heimat(self, alle):
        """Für jeden Text und jede Fläche: Anzahl der 9 Probepunkte der
        ursprünglichen Box ausserhalb, falls die Box mehrheitlich in der
        Fläche liegt (z. B. "m" in einem Klotz), sonst None.
        Sperrflächen sind nie Heimat."""
        pr = self._proben(np.array(alle)).reshape(-1, 2)
        self._heim = [[None] * len(self._pfade) for _ in alle]
        for j, (pf, hart) in enumerate(zip(self._pfade, self._hart)):
            if hart:
                continue
            drin = pf.contains_points(pr).reshape(len(alle), 9).sum(axis=1)
            for i, d in enumerate(drin):
                if d >= 5:
                    self._heim[i][j] = 9 - int(d)

    def _platziere(self):
        """Beschriftungen, die Linien, Flächenränder oder andere
        Beschriftungen berühren, auf den nächsten freien Platz schieben."""
        if not self.texte:
            return
        self._hindernisse()
        alle = [self._textbox(t) for t, _, _ in self.texte]
        self._heimat(alle)
        richt = np.array([geo.richtung(w) for w in np.arange(0, 360, 22.5)])
        radien = np.arange(0.03, 0.61, 0.03)
        for _ in range(2):
            for i, (t, bes, p0) in enumerate(self.texte):
                if t.get_gid() == "fest":
                    continue
                b0 = alle[i]
                k0 = self._kosten(i, b0[None, :], alle)[0]
                if k0 == 0:
                    continue
                rmax = 0.6
                if bes is not None and id(bes) in self.fuehrer:
                    rmax = 0.25
                achse = self.achsen.get(id(t))
                if achse is not None:
                    # nur entlang der Achse (z. B. Winkelhalbierende)
                    off = np.vstack([np.zeros((1, 2))] +
                                    [r * achse for r in radien] +
                                    [-r * achse for r in radien if r <= 0.12])
                else:
                    off = np.vstack([np.zeros((1, 2))] +
                                    [r * richt for r in radien if r <= rmax])
                boxen = b0[None, :] + np.hstack([off, off])
                k = self._kosten(i, boxen, alle)
                dist = np.hypot(*off.T)
                wert = k + 0.8 * dist / 0.6 * (k > 0) + dist * 1e-3
                wert[k == 0] = dist[k == 0] - 1e3
                j = int(np.argmin(wert))
                if j == 0 or k[j] >= k0:
                    continue
                x, y = t.get_position()
                t.set_position((x + off[j, 0], y + off[j, 1]))
                alle[i] = boxen[j]

    def pruefe(self):
        befunde = []
        if not self.texte:
            return befunde
        self._hindernisse()
        alle = [self._textbox(t) for t, _, _ in self.texte]
        if not hasattr(self, "_heim"):
            self._heimat(alle)
        for i, (t, _, _) in enumerate(self.texte):
            if t.get_gid() == "fest":
                continue
            k = self._kosten(i, alle[i][None, :], alle)[0]
            if k > 0:
                befunde.append(f"Kollision ({int(k)}): {t.get_text()!r}")
        return befunde

    def speichern(self, streng=False):
        # zweimal setzen: Textgrössen hängen vom Massstab ab
        self._setze(*self._grenzen(mit_text=False))
        self._setze(*self._grenzen(mit_text=True))
        self._setze(*self._grenzen(mit_text=True))
        if self.platzieren:
            self._platziere()
            self._setze(*self._grenzen(mit_text=True))
        befunde = self.pruefe()
        AUSGABE.mkdir(parents=True, exist_ok=True)
        ziel = AUSGABE / f"{self.name}.pdf"
        self.fig.savefig(ziel)
        plt.close(self.fig)
        for b in befunde:
            print(f"  [{self.name}] {b}")
        if streng and befunde:
            raise SystemExit(f"{self.name}: {len(befunde)} Befunde")
        return befunde
