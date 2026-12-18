"""Kleiner Raymarching-Renderer für räumliche Körper (numpy, ohne GPU).

Die Körper werden als vorzeichenbehaftete Abstandsfunktionen (SDF)
beschrieben und mit derselben Parallelprojektion wie ``raum.Ansicht``
gerendert: Ein Punkt (x, y, z) landet auf dem Bildschirmpunkt
(x, z cos el + y sin el). Damit passen Vektorpfeile und Beschriftungen,
die mit ``Ansicht.p`` gesetzt werden, exakt auf das Bild.

Beleuchtung: Hauptlicht links oben vorne, Aufhelllicht rechts, Umgebungs-
licht mit Umgebungsverdeckung (AO), weiche Schatten, dezente Glanzlichter,
feine Konturlinie an Silhouetten und Kanten. Optional wirft die Szene einen
weichen Schatten auf eine unsichtbare Bodenebene.
"""
import numpy as np

# ----------------------------------------------------------------------
# Abstandsfunktionen (p: Array (N, 3))
# ----------------------------------------------------------------------


def _len(v):
    return np.sqrt(np.sum(v * v, axis=-1))


def kugel(c, r):
    c = np.asarray(c, float)
    return lambda p: _len(p - c) - r


def quader(c, halb, rund=0.0, rot=None):
    """Quader mit Halbachsen ``halb``, Kanten um ``rund`` abgerundet;
    ``rot``: 3x3-Drehmatrix (Körper -> Welt)."""
    c = np.asarray(c, float)
    b = np.asarray(halb, float) - rund
    R = np.eye(3) if rot is None else np.asarray(rot, float)

    def f(p):
        q = np.abs((p - c) @ R) - b
        aussen = _len(np.maximum(q, 0))
        innen = np.minimum(np.max(q, axis=-1), 0)
        return aussen + innen - rund
    return f


def zylinder(c, r, halbhoehe, rund=0.0, rot=None):
    """Zylinder mit Achse z (im Körpersystem)."""
    c = np.asarray(c, float)
    R = np.eye(3) if rot is None else np.asarray(rot, float)

    def f(p):
        q = (p - c) @ R
        d = np.stack([np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2) - (r - rund),
                      np.abs(q[:, 2]) - (halbhoehe - rund)], axis=-1)
        return (np.minimum(np.max(d, axis=-1), 0) +
                _len(np.maximum(d, 0)) - rund)
    return f


def kegelstumpf(c, h, r1, r2):
    """Kegelstumpf mit Achse z: Grundfläche (Radius r1) bei c, Deckfläche
    (Radius r2) bei c + h (exakte SDF nach I. Quilez)."""
    c = np.asarray(c, float)
    hh = h / 2

    def f(p):
        q0 = p - c - np.array([0, 0, hh])
        qx = np.sqrt(q0[:, 0] ** 2 + q0[:, 1] ** 2)
        qy = q0[:, 2]
        k1 = np.array([r2, hh])
        k2 = np.array([r2 - r1, 2 * hh])
        rr = np.where(qy < 0, r1, r2)
        ca = np.stack([qx - np.minimum(qx, rr), np.abs(qy) - hh], axis=-1)
        q = np.stack([qx, qy], axis=-1)
        t = np.clip(((k1 - q) @ k2) / (k2 @ k2), 0, 1)
        cb = q - k1 + k2 * t[:, None]
        s = np.where((cb[:, 0] < 0) & (ca[:, 1] < 0), -1.0, 1.0)
        return s * np.sqrt(np.minimum(np.sum(ca * ca, -1),
                                      np.sum(cb * cb, -1)))
    return f


def stab(a, b, r):
    """Kapsel (Draht, Stange) von a nach b mit Radius r."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ba = b - a
    bb = ba @ ba

    def f(p):
        pa = p - a
        h = np.clip((pa @ ba) / bb, 0, 1)
        return _len(pa - h[:, None] * ba) - r
    return f


def vereinigung(*fs, k=0.0):
    """Vereinigung; mit k > 0 weich verschmolzen (Gelenke, Übergänge)."""
    def f(p):
        d = fs[0](p)
        for g in fs[1:]:
            e = g(p)
            if k > 0:
                h = np.clip(0.5 + 0.5 * (e - d) / k, 0, 1)
                d = e * (1 - h) + d * h - k * h * (1 - h)
            else:
                d = np.minimum(d, e)
        return d
    return f


def schnitt(*fs):
    return lambda p: np.max(np.stack([f(p) for f in fs]), axis=0)


def ebene(normale, punkt):
    n = np.asarray(normale, float)
    n = n / np.linalg.norm(n)
    p0 = np.asarray(punkt, float)
    return lambda p: (p - p0) @ n


def prisma(punkte2d, y0, y1, rund=0.0):
    """Gerades Prisma: konvexes Polygon in der x-z-Ebene (Gegenuhrzeigersinn),
    ausgedehnt von y0 bis y1 (z. B. Keil der schiefen Ebene)."""
    pts = np.asarray(punkte2d, float)
    ebenen = []
    for a, b in zip(pts, np.roll(pts, -1, axis=0)):
        d = b - a
        n2 = np.array([d[1], -d[0]])  # Aussennormale (x, z)
        n2 = n2 / np.linalg.norm(n2)
        ebenen.append((np.array([n2[0], 0, n2[1]]),
                       np.array([a[0], 0, a[1]])))
    ym, yh = (y0 + y1) / 2, (y1 - y0) / 2

    def f(p):
        d = np.full(len(p), -1e9)
        for n, a in ebenen:
            d = np.maximum(d, (p - a) @ n + rund)
        d = np.maximum(d, np.abs(p[:, 1] - ym) - yh + rund)
        return d - rund
    return f


# ----------------------------------------------------------------------
# Szene und Renderer
# ----------------------------------------------------------------------
class Koerper:
    def __init__(self, sdf, farbe, glanz=0.25, haerte=40, kontur=True):
        self.sdf = sdf
        self.farbe = np.asarray(farbe, float)
        self.glanz = glanz
        self.haerte = haerte
        self.kontur = kontur


class Szene:
    def __init__(self, ansicht, boden_z=None, schattenstaerke=0.32,
                 licht=(-0.5, -0.65, 0.75), schattenlicht=None,
                 schattenfarbe=0.1, schatten_weich=0.09):
        self.ans = ansicht
        self.schattenfarbe = schattenfarbe
        self.schatten_weich = schatten_weich
        self.schattenlicht = (None if schattenlicht is None else
                              np.asarray(schattenlicht, float) /
                              np.linalg.norm(schattenlicht))
        self.koerper = []
        self.boden_z = boden_z
        self.schattenstaerke = schattenstaerke
        L = np.asarray(licht, float)
        self.licht = L / np.linalg.norm(L)
        self.fuell = np.array([0.7, -0.4, 0.3]) / np.linalg.norm(
            [0.7, -0.4, 0.3])

    def add(self, sdf, farbe, **kw):
        self.koerper.append(Koerper(sdf, farbe, **kw))

    def _abstand(self, p, mit_id=False):
        ds = np.stack([k.sdf(p) for k in self.koerper])
        if mit_id:
            i = np.argmin(ds, axis=0)
            return ds[i, np.arange(len(p))], i
        return ds.min(axis=0)

    def _normale(self, p, e=2e-3):
        n = np.zeros_like(p)
        for k in range(3):
            d = np.zeros(3)
            d[k] = e
            n[:, k] = self._abstand(p + d) - self._abstand(p - d)
        return n / (_len(n)[:, None] + 1e-12)

    def _marsch(self, o, d, tmax, schritte=160, eps=1e-3):
        t = np.zeros(len(o))
        treffer = np.zeros(len(o), bool)
        aktiv = np.ones(len(o), bool)
        for _ in range(schritte):
            idx = np.nonzero(aktiv)[0]
            if len(idx) == 0:
                break
            dist = self._abstand(o[idx] + t[idx, None] * d)
            t[idx] += dist * 0.95
            treffer[idx[dist < eps]] = True
            aktiv[idx[(dist < eps) | (t[idx] > tmax)]] = False
        return t, treffer

    def _schatten(self, p, L, k=10.0, tmax=30.0, schritte=60):
        res = np.ones(len(p))
        t = np.full(len(p), 0.02)
        aktiv = np.ones(len(p), bool)
        for _ in range(schritte):
            idx = np.nonzero(aktiv)[0]
            if len(idx) == 0:
                break
            h = self._abstand(p[idx] + t[idx, None] * L)
            res[idx] = np.minimum(res[idx], np.clip(k * h / t[idx], 0, 1))
            t[idx] += np.clip(h, 0.02, 0.5)
            aktiv[idx[(h < 1e-4) | (t[idx] > tmax)]] = False
        return np.clip(res, 0, 1)

    def _ao(self, p, n, n_proben=5, schritt=0.06):
        occ = np.zeros(len(p))
        w = 1.0
        for i in range(1, n_proben + 1):
            h = schritt * i
            occ += w * (h - self._abstand(p + h * n))
            w *= 0.6
        return np.clip(1 - 2.2 * occ, 0, 1)

    def render(self, x0, x1, y0, y1, dpi=300, ueberabtastung=2):
        """Bild für den Bildschirmbereich [x0, x1] x [y0, y1] (cm)."""
        px_cm = dpi / 2.54 * ueberabtastung
        W = int(np.ceil((x1 - x0) * px_cm))
        H = int(np.ceil((y1 - y0) * px_cm))
        xs = x0 + (np.arange(W) + 0.5) / px_cm
        ys = y1 - (np.arange(H) + 0.5) / px_cm
        X, Y = np.meshgrid(xs, ys)
        M = self.ans.M
        d = self.ans.blickrichtung()
        T = 40.0
        scr = np.column_stack([X.ravel(), Y.ravel()]) - self.ans.u
        o = scr @ np.linalg.pinv(M).T - T * d
        n_pix = len(o)
        t, treffer = self._marsch(o, d, 2 * T + 20)
        farbe = np.zeros((n_pix, 3))
        alpha = np.zeros(n_pix)
        ident = np.full(n_pix, -1)
        tiefe = np.full(n_pix, np.inf)
        idx = np.nonzero(treffer)[0]
        if len(idx):
            p = o[idx] + t[idx, None] * d
            _, kid = self._abstand(p, mit_id=True)
            n = self._normale(p)
            L = self.licht
            diff = np.clip(n @ L, 0, 1)
            sch = self._schatten(p + 2e-3 * n, L)
            fuell = np.clip(n @ self.fuell, 0, 1)
            ao = self._ao(p, n)
            hvec = L - d
            hvec /= np.linalg.norm(hvec)
            for j, k in enumerate(self.koerper):
                m = kid == j
                if not m.any():
                    continue
                spec = np.clip(n[m] @ hvec, 0, 1) ** k.haerte
                hell = (0.48 * ao[m] + 0.58 * diff[m] * (0.3 + 0.7 * sch[m])
                        + 0.2 * fuell[m] * ao[m])
                c = k.farbe * hell[:, None] + (k.glanz * spec * sch[m])[:,
                                                                         None]
                # Kantenlicht (Fresnel) für Tiefe
                fres = (1 - np.clip(-(n[m] @ d), 0, 1)) ** 3
                c = c * (1 - 0.18 * fres[:, None]) + 0.0
                farbe[idx[m]] = np.clip(c, 0, 1)
            alpha[idx] = 1
            ident[idx] = kid
            tiefe[idx] = t[idx]
        # Schattenfänger: unsichtbarer Boden (harter Schatten, danach weich
        # gezeichnet; Kontaktverdunkelung über AO)
        if self.boden_z is not None:
            from scipy.ndimage import gaussian_filter
            alle = np.arange(n_pix)
            tb = (self.boden_z - o[:, 2]) / d[2]
            pb = o + tb[:, None] * d
            sch = np.ones(n_pix)
            ok = tb > 0
            Ls = self.licht if self.schattenlicht is None else \
                self.schattenlicht
            sch[ok] = self._schatten(pb[ok] + np.array([0, 0, 1e-3]),
                                     Ls, k=40.0, schritte=90)
            ao = np.ones(n_pix)
            ao[ok] = self._ao(pb[ok], np.tile([0, 0, 1.0], (ok.sum(), 1)),
                              schritt=0.05)
            sigma = max(self.schatten_weich * px_cm, 0.5)
            sch = gaussian_filter(sch.reshape(H, W), sigma).ravel()
            ao = gaussian_filter(ao.reshape(H, W), sigma * 0.5).ravel()
            a = self.schattenstaerke * (1 - sch * (0.7 + 0.3 * ao))
            # weich ausblenden zum Bildrand hin
            rest = alle[~treffer & ok]
            alpha[rest] = np.clip(a[rest], 0, 1)
            farbe[rest] = np.asarray(self.schattenfarbe, float)
        # Konturen aus Objektnummer und Tiefe
        ident = ident.reshape(H, W)
        tiefe = tiefe.reshape(H, W)
        kante = np.zeros((H, W), bool)
        for ax in (0, 1):
            a_ = ident != np.roll(ident, 1, axis=ax)
            tv = np.abs(np.where(np.isfinite(tiefe), tiefe, 1e3) -
                        np.where(np.isfinite(np.roll(tiefe, 1, axis=ax)),
                                 np.roll(tiefe, 1, axis=ax), 1e3)) > 0.25
            kante |= a_ | tv
        kante[0, :] = kante[:, 0] = False
        mit_kontur = np.array([k.kontur for k in self.koerper] + [False])
        kante &= (mit_kontur[ident] | mit_kontur[np.roll(ident, 1, 0)] |
                  mit_kontur[np.roll(ident, 1, 1)])
        farbe = farbe.reshape(H, W, 3)
        alpha = alpha.reshape(H, W)
        kfarbe = np.array([0.15, 0.22, 0.36])
        # Kante etwas verbreitern (eine Überabtastungs-Zelle)
        k2 = kante | np.roll(kante, -1, 0) | np.roll(kante, -1, 1)
        farbe[k2] = kfarbe
        alpha[k2] = np.maximum(alpha[k2], 1.0)
        rgba = np.dstack([farbe, alpha])
        s = ueberabtastung
        H2, W2 = H // s, W // s
        rgba = rgba[:H2 * s, :W2 * s]
        # Farbe mit Alpha gewichtet mitteln
        pre = rgba[..., :3] * rgba[..., 3:]
        pre = pre.reshape(H2, s, W2, s, 3).mean(axis=(1, 3))
        al = rgba[..., 3].reshape(H2, s, W2, s).mean(axis=(1, 3))
        col = np.where(al[..., None] > 1e-6, pre / np.maximum(al[..., None],
                                                               1e-6), 0)
        return np.dstack([col, al]), (x0, x0 + W2 * s / px_cm,
                                      y1 - H2 * s / px_cm, y1)
