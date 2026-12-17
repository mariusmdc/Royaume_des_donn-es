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
        self._adj = {}  
        self._nb_routes = 0

    def ajouter_ville(self, ville, x=None, y=None, region=None):
        if ville not in self._adj:
            self._adj[ville] = []

    def ajouter_route(self, a, b, distance):
        self.ajouter_ville(a)
        self.ajouter_ville(b)
        self._adj[a].append((b, distance))
        self._adj[b].append((a, distance))
        self._nb_routes += 1

    def voisins(self, ville):
        return self._adj.get(ville, [])

    def villes(self):
        return list(self._adj)

    def nb_routes(self):
        return self._nb_routes

    def __len__(self):
        return len(self._adj)

    def __contains__(self, ville):
        return ville in self._adj

def charger_carte(chemin_carte, chemin_villes=None):
    """carte.csv : ville_a,ville_b,distance sans en-tête.
villes.csv : ville,x,y,region avec en-tête."""
    carte = Carte()
    with open(chemin_carte, encoding='utf-8') as f:
        for ligne in csv.reader(f):
            carte.ajouter_route(ligne[0], ligne[1], float(ligne[2]))
    if chemin_villes:
        with open(chemin_villes, encoding='utf-8') as f:
            for row in csv.DictReader(f):
                carte.ajouter_ville(row['ville'], x=row.get('x'), y=row.get('y'), region=row.get('region'))
    return carte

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
