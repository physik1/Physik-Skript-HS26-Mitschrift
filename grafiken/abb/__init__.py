"""Abbildungsbibliothek des Skripts.

Alle Skizzen werden in Zentimetern gezeichnet (1 Dateneinheit = 1 cm im
gedruckten Skript) und als Vektor-PDF nach ``abbildungen/pdf/`` geschrieben.
Die Geometrie wird berechnet (Lotfusspunkte, Tangenten, Schnittpunkte),
nicht von Hand platziert. Nach dem Zeichnen prüft ``Skizze.speichern``
automatisch auf überlappende Beschriftungen und abgeschnittene Elemente.
"""
from .stil import *          # noqa: F401,F403
from .skizze import Skizze   # noqa: F401
from . import geo, raum      # noqa: F401

ALLE = {}


def abbildung(name):
    """Dekorator: Abbildungsfunktion unter ``name`` registrieren."""
    def reg(f):
        ALLE[name] = f
        return f
    return reg


from .graph import Graph  # noqa: E402,F401
