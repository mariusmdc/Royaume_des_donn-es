"""J1 · Le bestiaire : charger, nettoyer, rapporter.

Écrivez vos règles de nettoyage dans le README et donnez la complexité de chaque fonction.
"""
import csv
import statistics
from collections import Counter
from dataclasses import dataclass
from typing import Optional
COLONNES = ['nom', 'type', 'niveau', 'pv', 'attaque', 'defense', 'vitesse', 'region', 'butin', 'puissance']
REGIONS = ['Nord-Givre', 'Sylvebois', 'Roc-Noir', 'Marécages', 'Désert-Ocre', 'Côte-Azur', 'Hautes-Terres', 'Vallée-Lumen']
STATS = ('pv', 'attaque', 'defense', 'vitesse')
BORNES = {'niveau': (1, 100), 'pv': (1, 5000), 'attaque': (0, 200), 'defense': (0, 200), 'vitesse': (1, 10)}
_REGIONS_MIN = {r.lower(): r for r in REGIONS}

@dataclass
class Creature:
    nom: str
    type: str
    niveau: int
    pv: int
    attaque: int
    defense: int
    vitesse: int
    region: str
    butin: str
    puissance: Optional[float] = None

def charger_brut(chemin):
    """Lit le CSV tel quel : une liste de dictionnaires de chaînes."""
    with open(chemin, encoding='utf-8', newline='') as fichier:
        return list(csv.DictReader(fichier))


def nettoyer_ligne(ligne):
    """Normalise une ligne brute.
Renvoie un dict (valeurs manquantes ou impossibles à None), ou None si la
ligne est inutilisable (nom, type ou niveau absent, niveau hors 1..100)."""
    nom = ligne['nom'].strip()
    type_creature = ligne['type'].strip().lower()

    try:
        niveau = int(ligne['niveau'])
    except ValueError:
        return None

    if nom == '' or type_creature == '' or niveau < 1 or niveau > 100:
        return None

    propre = {'nom': nom, 'type': type_creature, 'niveau': niveau}

    for stat in STATS:
        try:
            valeur = int(float(ligne[stat]))
        except ValueError:
            valeur = None
        if valeur is not None:
            mini, maxi = BORNES[stat]
            if valeur < mini or valeur > maxi:
                valeur = None
        propre[stat] = valeur

    region = ligne['region'].strip().lower()
    if region in _REGIONS_MIN:
        propre['region'] = _REGIONS_MIN[region]
    else:
        propre['region'] = None

    butin = ligne['butin'].strip()
    if butin == '':
        butin = None
    propre['butin'] = butin

    try:
        propre['puissance'] = float(ligne['puissance'])
    except ValueError:
        propre['puissance'] = None

    return propre


def nettoyer(lignes):
    """Nettoie toutes les lignes. Renvoie (creatures, rapport)."""
    propres = [r for l in lignes if (r := nettoyer_ligne(l)) is not None]
    rejetees = len(lignes) - len(propres)

    vus = {(l["nom"].lower(), l["type"]): l for l in reversed(propres)}
    doublons = len(propres) - len(vus)
    propres = list(vus.values())

    valeurs = {}
    frequences = {}
    for l in propres:
        for col in STATS:
            if l[col] is not None:
                valeurs.setdefault((l["type"], col), []).append(l[col])
        for col in ("region", "butin"):
            if l[col] is not None:
                frequences.setdefault((l["type"], col), Counter())[l[col]] += 1

    medianes_globales = {col: statistics.median(l[col] for l in propres if l[col] is not None)
                         for col in STATS}

    def remplacement(type_creature, col):
        if col in STATS:
            connues = valeurs.get((type_creature, col))
            return int(statistics.median(connues)) if connues else int(medianes_globales[col])
        compteur = frequences.get((type_creature, col))
        return compteur.most_common(1)[0][0] if compteur else "inconnu"

    remplacements = {"stats_remplacees": 0, "regions_remplacees": 0, "butins_remplaces": 0}
    cle_rapport = {"region": "regions_remplacees", "butin": "butins_remplaces"}
    for l in propres:
        for col in (*STATS, "region", "butin"):
            if l[col] is None:
                l[col] = remplacement(l["type"], col)
                remplacements[cle_rapport.get(col, "stats_remplacees")] += 1

    rapport = {
        "lignes_brutes": len(lignes),
        "rejetees": rejetees,
        "doublons": doublons,
        **remplacements,
        "puissances_inconnues": sum(1 for l in propres if l["puissance"] is None),
        "creatures": len(propres),
    }
    return [Creature(**l) for l in propres], rapport

def charger_bestiaire(chemin):
    """charger_brut puis nettoyer. Renvoie (creatures, rapport)."""
    lignes = charger_brut(chemin)
    return nettoyer(lignes)