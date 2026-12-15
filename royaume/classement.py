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
    if key is None:
        key = lambda x: x
    if len(t) <= 1:
        return list(t)
    m = len(t) // 2
    gauche = tri_fusion(t[:m], key)
    droite = tri_fusion(t[m:], key)
    return fusion(gauche, droite, key)

def fusion(gauche, droite, key):
    """Fusionne deux listes triées ; <= garde l'ordre de départ (stabilité)."""
    r = []
    i, j = 0, 0
    while i < len(gauche) and j < len(droite):
        if key(gauche[i]) <= key(droite[j]):
            r.append(gauche[i]); i += 1
        else:
            r.append(droite[j]); j += 1
    return r + gauche[i:] + droite[j:]

def cle_classement(c):
    """Région, puis danger décroissant, puis nom."""
    return (c.region, -danger(c), c.nom)

def classer(creatures):
    """Classement complet avec le tri fusion maison."""
    return tri_fusion(creatures, key=cle_classement)

def top_k_par_region(creatures, k=20):
    """Les k plus dangereuses de chaque région, du plus au moins dangereux.
Un tas-min de taille k par région."""
    tas_par_region = defaultdict(list)
    numero_arrivee = itertools.count()

    for creature in creatures:
        tas_de_la_region = tas_par_region[creature.region]
        heapq.heappush(tas_de_la_region, (danger(creature), next(numero_arrivee), creature))
        if len(tas_de_la_region) > k:
            heapq.heappop(tas_de_la_region)

    meilleures_par_region = {}
    for region, tas_de_la_region in tas_par_region.items():
        creatures_gardees = [creature for _, _, creature in tas_de_la_region]
        meilleures_par_region[region] = sorted(creatures_gardees, key=cle_classement)
    return meilleures_par_region

def index_par_type(creatures):
    """Renvoie un defaultdict(list) type -> [Creature]."""
    index = defaultdict(list)
    for c in creatures:
        index[c.type].append(c)
    return index

def top_butins(creatures, k=10):
    """Renvoie les k butins les plus fréquents sous forme de [(butin, nombre)]."""
    compteur = defaultdict(int)
    for c in creatures:
        if c.butin:
            compteur[c.butin] += 1
    return sorted(compteur.items(), key=lambda x: x[1], reverse=True)[:k]

def index_par_nom(creatures):
    """Renvoie un dictionnaire nom -> Creature."""
    return {c.nom: c for c in creatures}

def tri_comptage_niveau(creatures):
    """Bonus J2 : tri par niveau (1..100), stable."""
    cases = [[] for _ in range(101)]
    for creature in creatures:
        cases[creature.niveau].append(creature)
    resultat = []
    for case in cases:
        resultat.extend(case)
    return resultat

class IndexNiveau:
    """Liste triée par niveau, construite une fois."""
    def __init__(self, creatures):
        self._creatures = sorted(creatures, key=lambda c: c.niveau)
        self._niveaux = [c.niveau for c in self._creatures]



    def creatures_entre(self, a, b):
        """Créatures de niveau dans [a, b]."""
        if a > b:
            return []
        debut = premiere_position(self._niveaux, a)
        fin = position_apres(self._niveaux, b)
        return self._creatures[debut:fin]


if __name__ == '__main__':
    # Test rapide : python3 -m royaume.classement
    from types import SimpleNamespace
    from royaume.bestiaire import charger_bestiaire

    # 1) Données mock, résultats calculés à la main
    assert danger(SimpleNamespace(niveau=10, attaque=30, vitesse=5, defense=6)) == 50.0
    assert danger(SimpleNamespace(niveau=1, attaque=0, vitesse=1, defense=0)) == 1.0
    print('danger : tests mock OK')

    # tri_fusion : exemple du sujet, entrée non modifiée, nouvelle liste
    original = [5, 2, 8]
    assert tri_fusion(original) == [2, 5, 8]
    assert original == [5, 2, 8], 'la liste d\'entrée a été modifiée'
    assert tri_fusion([]) == [] and tri_fusion([1]) == [1]
    un = [1]
    assert tri_fusion(un) is not un, 'doit renvoyer une NOUVELLE liste'
    # key + stabilité : tri par longueur, les égaux gardent leur ordre
    mots = ['bb', 'a', 'cc', 'd', 'ee']
    assert tri_fusion(mots, key=len) == ['a', 'd', 'bb', 'cc', 'ee']
    # comparaison avec sorted() sur des données aléatoires
    import random
    for _ in range(200):
        l = [random.randint(0, 20) for _ in range(random.randint(0, 40))]
        assert tri_fusion(l) == sorted(l)
        paires = [(random.randint(0, 5), i) for i in range(len(l))]
        assert tri_fusion(paires, key=lambda p: p[0]) == sorted(paires, key=lambda p: p[0])
    print('tri_fusion : tests OK')

    # 2) Vraies données issues du bestiaire nettoyé
    creatures, rapport = charger_bestiaire('donnees/bestiaire.csv')
    print(rapport)
    plus_dangereuses = sorted(creatures, key=danger, reverse=True)[:5]
    for c in plus_dangereuses:
        print(f'{danger(c):8.2f}  {c.nom} (niv {c.niveau}, atk {c.attaque}, vit {c.vitesse}, def {c.defense})')

    # 3) Bonus : tri par comptage vs sorted()
    from royaume.mesures import mesurer
    res = tri_comptage_niveau(creatures)
    ref = sorted(creatures, key=lambda c: c.niveau)
    assert res == ref and res is not creatures      # même résultat, stable
    assert all(a is b for a, b in zip(res, ref))
    print('tri_comptage_niveau : tests OK')
    gros = [random.choice(creatures) for _ in range(1_000_000)]
    def meilleur(f, *a, n=5):
        return min(mesurer(f, *a)[1] for _ in range(n))
    t1 = meilleur(tri_comptage_niveau, gros)
    t2 = meilleur(lambda l: sorted(l, key=lambda c: c.niveau), gros)
    print(f'1 000 000 créatures : comptage {t1:.3f}s, sorted {t2:.3f}s (x{t2/t1:.1f})')
