"""Gliederpuppe aus Kapseln für Personen in Skizzen (gerendert)."""
import numpy as np

from . import render


def puppe(gelenke, rumpf_r=0.24, glied_r=0.095, kopf_r=0.19, k=0.06):
    """``gelenke``: dict mit 3D-Punkten (Becken, Brust, Hals, Kopf,
    Schulter_l/r, Ellbogen_l/r, Hand_l/r, Huefte_l/r, Knie_l/r, Fuss_l/r).
    Gibt eine weich verschmolzene SDF zurück."""
    g = {n: np.asarray(p, float) for n, p in gelenke.items()}
    teile = [render.stab(g["Becken"], g["Brust"], rumpf_r),
             render.stab(g["Brust"], g["Hals"], 0.09),
             render.kugel(g["Kopf"], kopf_r)]
    for s in ("l", "r"):
        teile += [render.stab(g["Brust"], g[f"Schulter_{s}"], 0.11),
                  render.stab(g[f"Schulter_{s}"], g[f"Ellbogen_{s}"], glied_r),
                  render.stab(g[f"Ellbogen_{s}"], g[f"Hand_{s}"],
                              glied_r * 0.85),
                  render.stab(g["Becken"], g[f"Huefte_{s}"], 0.15),
                  render.stab(g[f"Huefte_{s}"], g[f"Knie_{s}"], glied_r * 1.25),
                  render.stab(g[f"Knie_{s}"], g[f"Fuss_{s}"], glied_r)]
    return render.vereinigung(*teile, k=k)


def silhouette(glieder, kopf=None, aufloesung=24):
    """Flache Umrisslinie einer Person aus Kapseln (2D, Vektorstil).

    ``glieder``: Liste von (p, q, r) mit 2D-Punkten und Radius,
    ``kopf``: (mitte, r). Gibt die Punkte des vereinigten Umrisses zurück.
    """
    from shapely.geometry import LineString, Point
    from shapely.ops import unary_union
    teile = [LineString([tuple(p), tuple(q)]).buffer(r, quad_segs=aufloesung)
             for p, q, r in glieder]
    if kopf is not None:
        teile.append(Point(*kopf[0]).buffer(kopf[1], quad_segs=aufloesung))
    u = unary_union(teile)
    if u.geom_type != "Polygon":
        u = max(u.geoms, key=lambda g: g.area)
    return np.array(u.exterior.coords)


# ----------------------------------------------------------------------
# Piktogramm-Figur (flacher Stil, einheitliche Proportionen)
# ----------------------------------------------------------------------
# Längen in Einheiten der Körpergrösse H (Fussohle bis Scheitel ~ 1).
PROPORTIONEN = {
    "rumpf": 0.30, "oberarm": 0.165, "unterarm": 0.15, "oberschenkel": 0.245,
    "unterschenkel": 0.245, "fuss": 0.075,
    "r_rumpf": 0.076, "r_arm": 0.03, "r_bein": 0.04, "r_kopf": 0.063,
    "hals": 0.158, "schulter_tief": 0.035,
}
# Massenanteile für den Schwerpunkt (nach anthropometrischen Tabellen)
MASSEN = {"rumpf": 0.50, "kopf": 0.08, "oberarm": 0.028, "unterarm": 0.022,
          "oberschenkel": 0.10, "unterschenkel": 0.061}

FIGUR_NAH = (66 / 255, 84 / 255, 116 / 255)
FIGUR_FERN = (150 / 255, 163 / 255, 186 / 255)


def _r(w):
    a = np.radians(w)
    return np.array([np.cos(a), np.sin(a)])


def gelenke(becken, pose, H=1.0):
    """Gelenkpunkte aus absoluten Segmentwinkeln (Grad, 0 = +x, 90 = oben).

    ``pose``: rumpf, oberarm_v/unterarm_v, oberarm_h/unterarm_h,
    oberschenkel_v/unterschenkel_v, oberschenkel_h/unterschenkel_h
    (v = vorne/nah, h = hinten/fern), optional fuss_v/fuss_h, blick (+1/-1).
    """
    L = {k: v * H for k, v in PROPORTIONEN.items()}
    b = np.asarray(becken, float)
    g = {"becken": b}
    e = _r(pose["rumpf"])
    g["schulter"] = b + L["rumpf"] * e
    g["kopf"] = g["schulter"] + L["hals"] * e
    arm0 = g["schulter"] - L["schulter_tief"] * e
    blick = pose.get("blick", 1)
    for s in ("v", "h"):
        g[f"arm0_{s}"] = arm0
        g[f"ellbogen_{s}"] = arm0 + L["oberarm"] * _r(pose[f"oberarm_{s}"])
        g[f"hand_{s}"] = g[f"ellbogen_{s}"] + L["unterarm"] * _r(
            pose[f"unterarm_{s}"])
        g[f"knie_{s}"] = b + L["oberschenkel"] * _r(pose[f"oberschenkel_{s}"])
        g[f"ferse_{s}"] = g[f"knie_{s}"] + L["unterschenkel"] * _r(
            pose[f"unterschenkel_{s}"])
        wf = pose.get(f"fuss_{s}", pose[f"unterschenkel_{s}"] + 90 * blick)
        g[f"zehe_{s}"] = g[f"ferse_{s}"] + L["fuss"] * _r(wf)
    return g


def schwerpunkt(g):
    teile = [("rumpf", g["becken"], g["schulter"]),
             ("kopf", g["kopf"], g["kopf"])]
    for s in ("v", "h"):
        teile += [("oberarm", g[f"arm0_{s}"], g[f"ellbogen_{s}"]),
                  ("unterarm", g[f"ellbogen_{s}"], g[f"hand_{s}"]),
                  ("oberschenkel", g["becken"], g[f"knie_{s}"]),
                  ("unterschenkel", g[f"knie_{s}"], g[f"ferse_{s}"])]
    m = np.array([MASSEN[n] for n, _, _ in teile])
    p = np.array([(a + b) / 2 for _, a, b in teile])
    return (m[:, None] * p).sum(axis=0) / m.sum()


def _kapseln(segmente, aufl=16):
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    u = unary_union([LineString([tuple(p), tuple(q)]).buffer(
        r, quad_segs=aufl) if np.hypot(*(np.asarray(q) - p)) > 1e-9 else
        LineString([tuple(p), tuple(np.asarray(p) + 1e-6)]).buffer(r)
        for p, q, r in segmente])
    if u.geom_type != "Polygon":
        u = max(u.geoms, key=lambda x: x.area)
    return np.array(u.exterior.coords)


def figur(s, becken, pose, H=1.0, z=5, nah=FIGUR_NAH, fern=FIGUR_FERN):
    """Zeichnet die Piktogramm-Figur und gibt die Gelenkpunkte zurück
    (inklusive Schwerpunkt unter dem Schlüssel "S")."""
    from matplotlib.patches import Polygon
    g = gelenke(becken, pose, H)
    L = {k: v * H for k, v in PROPORTIONEN.items()}

    alle = []

    def glied(teile, farbe, zz, rand=True):
        pts = _kapseln(teile)
        alle.append(pts)
        s.ax.add_patch(Polygon(pts, closed=True, fc=farbe,
                               ec=(1, 1, 1) if rand else "none",
                               lw=0.9 if rand else 0, zorder=zz,
                               joinstyle="round"))
        s.punkte.append(pts)
        s._merke(np.vstack([pts, pts[:1]]), None, strich=False, flaeche=True)

    for sx, farbe, zz in (("h", fern, z - 0.4), ("v", nah, z + 0.4)):
        glied([(g["becken"], g[f"knie_{sx}"], L["r_bein"]),
               (g[f"knie_{sx}"], g[f"ferse_{sx}"], L["r_bein"] * 0.85),
               (g[f"ferse_{sx}"], g[f"zehe_{sx}"], L["r_bein"] * 0.6)],
              farbe, zz)
        glied([(g[f"arm0_{sx}"], g[f"ellbogen_{sx}"], L["r_arm"]),
               (g[f"ellbogen_{sx}"], g[f"hand_{sx}"], L["r_arm"] * 0.9)],
              farbe, zz + 0.1)
    glied([(g["becken"], g["schulter"], L["r_rumpf"])], nah, z, rand=False)
    kopf = np.column_stack([np.cos(np.linspace(0, 2 * np.pi, 60)),
                            np.sin(np.linspace(0, 2 * np.pi, 60))])
    s.ax.add_patch(Polygon(g["kopf"] + L["r_kopf"] * kopf, closed=True,
                           fc=nah, ec="none", zorder=z))
    s._merke(g["kopf"] + L["r_kopf"] * kopf, None, strich=False,
             flaeche=True)
    alle.append(g["kopf"] + L["r_kopf"] * kopf)
    g["umriss"] = np.vstack(alle)
    g["S"] = schwerpunkt(g)
    return g


# Grundposen (Blick nach +x)
POSE_STEHEN = dict(rumpf=90, oberarm_v=-88, unterarm_v=-85, oberarm_h=-92,
                   unterarm_h=-95, oberschenkel_v=-88, unterschenkel_v=-90,
                   oberschenkel_h=-92, unterschenkel_h=-90)
POSE_SITZEN = dict(rumpf=92, oberarm_v=-80, unterarm_v=-10, oberarm_h=-85,
                   unterarm_h=-15, oberschenkel_v=0, unterschenkel_v=-95,
                   oberschenkel_h=4, unterschenkel_h=-92)


def pose(basis, **aenderungen):
    p = dict(basis)
    p.update(aenderungen)
    return p


def gedreht(p, winkel):
    """Pose um ``winkel`` Grad gedreht (alle Segmentwinkel)."""
    q = dict(p)
    for k, v in p.items():
        if k != "blick":
            q[k] = v + winkel
    return q


def becken_fuer(pose_, H=1.0, S=None, boden=None, x=None, punkt=None,
                ziel=None):
    """Beckenposition, sodass der Schwerpunkt bei ``S`` liegt, oder sodass
    die Figur auf dem Boden ``boden`` steht (x = Beckenabszisse), oder dass
    das Gelenk ``punkt`` bei ``ziel`` liegt."""
    g0 = gelenke((0.0, 0.0), pose_, H)
    if S is not None:
        return np.asarray(S, float) - schwerpunkt(g0)
    if punkt is not None:
        return np.asarray(ziel, float) - g0[punkt]
    tief = min(g0[k][1] for k in g0 if k.startswith(("zehe", "ferse")))
    tief -= PROPORTIONEN["r_bein"] * 0.6 * H
    return np.array([x if x is not None else 0.0, boden - tief])
