"""J2 · Le classement des créatures.
"""
import heapq
import itertools
from collections import defaultdict
from royaume.recherche import position_apres, premiere_position

def danger(c):
    """niveau × (attaque + vitesse) / (défense + 1)."""
    danger = c.niveau * (c.attaque + c.vitesse) / (c.defense + 1)
    return danger

def tri_fusion(t, key=None):
    """Tri fusion stable, renvoie une nouvelle liste.
key : fonction qui donne la clé de tri d'un élément, comme pour sorted()
(par exemple key=cle_classement) ; None : on trie les éléments eux-mêmes."""
    raise NotImplementedError('J2 : à compléter')

def cle_classement(c):
    """Région, puis danger décroissant, puis nom."""
    raise NotImplementedError('J2 : à compléter')

def classer(creatures):
    """Classement complet avec le tri fusion maison."""
    raise NotImplementedError('J2 : à compléter')

def top_k_par_region(creatures, k=20):
    """Les k plus dangereuses de chaque région, du plus au moins dangereux.
Un tas-min de taille k par région."""
    raise NotImplementedError('J2 : à compléter')

def tri_comptage_niveau(creatures):
    """Bonus J2 : tri par niveau (1..100), stable."""
    raise NotImplementedError('J2 : à compléter')

class IndexNiveau:
    """Liste triée par niveau, construite une fois."""

    def __init__(self, creatures):
        raise NotImplementedError('J2 : à compléter')

    def creatures_entre(self, a, b):
        """Créatures de niveau dans [a, b]."""
        raise NotImplementedError('J2 : à compléter')
