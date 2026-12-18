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
        self._coord = {}
        self._region = {}

    def ajouter_ville(self, ville, x=None, y=None, region=None):
        if ville not in self._adj:
            self._adj[ville] = []
        if x is not None and y is not None:
            self._coord[ville] = (float(x), float(y))
        if region is not None:
            self._region[ville] = region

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

    def coordonnees(self, ville):
        return self._coord[ville]

    def region(self, ville):
        return self._region.get(ville)

def charger_carte(chemin_carte, chemin_villes=None):
    """carte.csv : ville_a,ville_b,distance sans en-tête.
villes.csv : ville,x,y,region avec en-tête."""
    carte = Carte()

    if chemin_villes is not None:
        with open(chemin_villes, encoding="utf-8", newline="") as cv:
            for ligne in csv.DictReader(cv):
                carte.ajouter_ville(ligne["ville"], ligne["x"], ligne["y"], ligne["region"])

    with open(chemin_carte, encoding='utf-8') as f:
        for ville_a, ville_b, distance in csv.reader(f):
            distance = float(distance)
            carte.ajouter_route(ville_a, ville_b, distance)
            
    return carte

def retirer_routes(carte, chemin_coupures):
    """Copie de la carte sans les routes de routes_coupees.csv (ville_a,ville_b)."""
    routes_coupees = set()
    with open(chemin_coupures, encoding="utf-8", newline="") as f:
        for ville_a, ville_b in csv.reader(f):
            routes_coupees.add(frozenset({ville_a, ville_b}))
    nouvelle_carte = Carte()
    for ville in carte.villes():
        nouvelle_carte.ajouter_ville(ville)
    for ville in carte.villes():
        for voisin, distance in carte.voisins(ville):
            if ville < voisin and frozenset({voisin, ville}) not in routes_coupees:
                nouvelle_carte.ajouter_route(ville, voisin, distance)
    return nouvelle_carte

def bfs_etapes(carte, depart):
    """Nombre minimal de routes depuis depart, pour chaque ville atteinte."""
    dist = {depart: 0}
    file = deque([depart])
    while file:
        u = file.popleft()
        for v, _ in carte.voisins(u):
            if v not in dist:
                dist[v] = dist[u] + 1
                file.append(v)
    return dist 

def atteignables(carte, depart, k):
    """Villes à k étapes ou moins : dict ville -> étapes."""
    etapes = bfs_etapes(carte, depart)  
    return {ville: nb for ville, nb in etapes.items() if nb <= k}  

def itineraire_etapes(carte, depart, arrivee):
    """Itinéraire avec le moins de routes (BFS + parent). [] si inaccessible."""
    parent = {depart: None}
    file = deque([depart])
    while file:
        ville = file.popleft()
        for voisin, _ in carte.voisins(ville):
            if voisin not in parent:
                parent[voisin] = ville
                file.append(voisin)
    return chemin(parent, arrivee)

def composantes(carte):
    """Liste des îlots (ensembles de villes), du plus grand au plus petit."""
    vus, comps = set(), []
    for ville in carte.villes():
        if ville not in vus:
            comp = set(bfs_etapes(carte, ville))
            vus |= comp
            comps.append(comp)
    return sorted(comps, key=len, reverse=True)

def chemin(parent, arrivee):
    """Remonte le dict parent depuis arrivee. [] si arrivee n'a pas été atteinte."""
    if arrivee not in parent:
        return []
    chemin = [arrivee]
    while parent[arrivee] is not None:
        arrivee = parent[arrivee]
        chemin.append(arrivee)
    return chemin[::-1]

def dijkstra(carte, depart, arrivee=None):
    """Distances minimales depuis depart.
Si arrivee est donnée, on s'arrête dès qu'elle sort du tas."""
    dist = {depart: 0}
    parent = {depart: None}
    tas = [(0, depart)]
    while tas:
        d, u = heapq.heappop(tas)
        if d > dist[u]:
            continue
        if u == arrivee:
            break
        for v, poids in carte.voisins(u):
            nd = d + poids
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                parent[v] = u
                heapq.heappush(tas, (nd, v))
    return dist, parent


def vol_oiseau(carte, a, b):
    x1, y1 = carte.coordonnees(a)
    x2, y2 = carte.coordonnees(b)
    return math.hypot(x1 - x2, y1 - y2)

def a_etoile(carte, depart, arrivee):
    """A* avec la distance à vol d'oiseau. Renvoie (cout, villes, nb_explores)."""
    if depart not in carte or arrivee not in carte:
        return (math.inf, [], 0)
    cout_g = {depart: 0.0}
    parent = {depart: None}
    tas = [(vol_oiseau(carte, depart, arrivee), 0.0, depart)]
    nb_explores = 0
    while tas:
        _, g, u = heapq.heappop(tas)
        if g > cout_g.get(u, math.inf):
            continue
        nb_explores += 1
        if u == arrivee:
            return (cout_g[arrivee], chemin(parent, arrivee), nb_explores)
        for v, poids in carte.voisins(u):
            ng = g + poids
            if ng < cout_g.get(v, math.inf):
                cout_g[v] = ng
                parent[v] = u
                f = ng + vol_oiseau(carte, v, arrivee)
                heapq.heappush(tas, (f, ng, v))
    return (math.inf, [], nb_explores)

def nb_explores_dijkstra(carte, depart, arrivee):
    """Nombre de villes sorties du tas par Dijkstra avec arrêt anticipé."""
    if depart not in carte:
        return 0
    cout = {depart: 0}
    tas = [(0, depart)]
    nb_explores = 0
    while tas:
        cout_ville, ville = heapq.heappop(tas)
        if cout_ville > cout[ville]:
            continue
        nb_explores += 1
        if ville == arrivee:
            break
        for voisin, distance in carte.voisins(ville):
            nouveau_cout = cout_ville + distance
            if voisin not in cout or nouveau_cout < cout[voisin]:
                cout[voisin] = nouveau_cout
                heapq.heappush(tas, (nouveau_cout, voisin))
    return nb_explores

def itineraire(carte, depart, arrivee):
    """Itinéraire le moins cher : (cout, villes). Fonction du tournoi."""
    if depart not in carte or arrivee not in carte:
        return math.inf, []
    if depart == arrivee:
        return 0, [depart]
    dist, parent = dijkstra(carte, depart, arrivee)
    if arrivee not in dist:
        return math.inf, []
    return dist[arrivee], chemin(parent, arrivee)

def cout_dangereux(carte, danger_region):
    """Bonus J5 : nouvelle carte où chaque route coûte distance + danger moyen
de la région d'arrivée (moyenne des deux extrémités)."""
    nouvelle_carte = Carte()
    for ville in carte.villes():
        x, y = carte.coordonnees(ville)
        nouvelle_carte.ajouter_ville(ville, x, y, carte.region(ville))
    for ville in carte.villes():
        for voisin, distance in carte.voisins(ville):
            if ville < voisin:
                danger_a = danger_region.get(carte.region(ville), 0)
                danger_b = danger_region.get(carte.region(voisin), 0)
                nouvelle_carte.ajouter_route(ville, voisin, distance + (danger_a + danger_b) / 2)
    return nouvelle_carte
