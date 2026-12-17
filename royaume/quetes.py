"""J5 · L'ordre des quêtes (tri topologique) et la tournée de la caravane.
"""
import json
import math
from collections import deque
from royaume.carte import itineraire

class CycleErreur(ValueError):
    """Levée quand un cycle rend l'ordre impossible ; .bloquees donne les quêtes jamais libérées
    (celles du cycle et celles qui en dépendent)."""

    def __init__(self, bloquees):
        super().__init__(f"cycle de dépendances : {len(bloquees)} quêtes jamais libérées ({', '.join(bloquees)})")
        self.bloquees = bloquees

def charger_quetes(chemin):
    """quetes.json -> dict id -> quête."""
    with open(chemin, encoding="utf-8") as f:
        liste_quetes = json.load(f)
    return {quete["id"]: quete for quete in liste_quetes}

def ordre_quetes(quetes):
    """Algorithme de Kahn : chaque quête après ses prérequis.
Lève CycleErreur si c'est impossible (il reste des quêtes jamais libérées)."""
    nb_prerequis = {}
    debloque = {}
    for identifiant, quete in quetes.items():
        nb_prerequis[identifiant] = len(quete["prerequis"])
        debloque[identifiant] = []
    for identifiant, quete in quetes.items():
        for prerequis in quete["prerequis"]:
            debloque[prerequis].append(identifiant)
    file = deque(identifiant for identifiant in quetes if nb_prerequis[identifiant] == 0)
    ordre = []
    while file:
        identifiant = file.popleft()
        ordre.append(identifiant)
        for suivante in debloque[identifiant]:
            nb_prerequis[suivante] -= 1
            if nb_prerequis[suivante] == 0:
                file.append(suivante)
    if len(ordre) < len(quetes):
        bloquees = sorted(identifiant for identifiant in quetes if nb_prerequis[identifiant] > 0)
        raise CycleErreur(bloquees)
    return ordre

def tournee(carte, quetes, ordre, depart='Port-Ciel'):
    """Visite les villes des quêtes dans l'ordre. Renvoie (cout_total, villes)."""
    cout_total = 0
    villes = [depart]
    position = depart
    for identifiant in ordre:
        destination = quetes[identifiant]["ville"]
        cout, trajet = itineraire(carte, position, destination)
        cout_total += cout
        villes.extend(trajet[1:])
        position = destination
    return cout_total, villes
