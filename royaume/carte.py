"""J4 · La carte : le graphe des routes et ses parcours.

Ce fichier sera complété en J5.
"""
import csv
import heapq
import math
from collections import defaultdict, deque

class Carte:
    """Graphe non orienté pondéré, en liste d'adjacence."""

    def __init__(self):
        raise NotImplementedError('J4 : à compléter')

    def ajouter_ville(self, ville, x=None, y=None, region=None):
        raise NotImplementedError('J4 : à compléter')

    def ajouter_route(self, a, b, distance):
        raise NotImplementedError('J4 : à compléter')

    def voisins(self, ville):
        """Liste de couples (ville voisine, distance)."""
        raise NotImplementedError('J4 : à compléter')

    def villes(self):
        raise NotImplementedError('J4 : à compléter')

    def nb_routes(self):
        raise NotImplementedError('J4 : à compléter')

    def __len__(self):
        raise NotImplementedError('J4 : à compléter')

    def __contains__(self, ville):
        raise NotImplementedError('J4 : à compléter')

def charger_carte(chemin_carte, chemin_villes=None):
    """carte.csv : ville_a,ville_b,distance sans en-tête.
villes.csv : ville,x,y,region avec en-tête."""
    raise NotImplementedError('J4 : à compléter')

def retirer_routes(carte, chemin_coupures):
    """Copie de la carte sans les routes de routes_coupees.csv (ville_a,ville_b)."""
    raise NotImplementedError('J4 : à compléter')

def bfs_etapes(carte, depart):
    """Nombre minimal de routes depuis depart, pour chaque ville atteinte."""
    raise NotImplementedError('J4 : à compléter')

def atteignables(carte, depart, k):
    """Villes à k étapes ou moins : dict ville -> étapes."""
    raise NotImplementedError('J4 : à compléter')

def itineraire_etapes(carte, depart, arrivee):
    """Itinéraire avec le moins de routes (BFS + parent). [] si inaccessible."""
    raise NotImplementedError('J4 : à compléter')

def composantes(carte):
    """Liste des îlots (ensembles de villes), du plus grand au plus petit."""
    raise NotImplementedError('J4 : à compléter')

def chemin(parent, arrivee):
    """Remonte le dict parent depuis arrivee. [] si arrivee n'a pas été atteinte."""
    raise NotImplementedError('J4 : à compléter')
