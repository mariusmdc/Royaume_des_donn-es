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
    type_creature = ligne['type'].strip()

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
    raise NotImplementedError('J1 : à compléter')

def charger_bestiaire(chemin):
    """charger_brut puis nettoyer. Renvoie (creatures, rapport)."""
    raise NotImplementedError('J1 : à compléter')
