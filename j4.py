"""J4 · La carte : chargement du graphe, villes atteignables depuis Port-Ciel,
îlots après les éboulements, itinéraire le plus court en routes, et mémoire
de la liste d'adjacence comparée à une matrice d'adjacence."""
from royaume.carte import (charger_carte, retirer_routes, bfs_etapes, atteignables,
                           itineraire_etapes, composantes)
from royaume.mesures import mesurer

DEPART = "Port-Ciel"
CHEMIN_CARTE = "donnees/carte.csv"
CHEMIN_COUPURES = "donnees/routes_coupees.csv"
NB_VILLES_TOURNOI = 100_000
OCTETS_PAR_CASE = 8

carte = charger_carte(CHEMIN_CARTE)
print(f"Carte chargée : {len(carte)} villes, {carte.nb_routes()} routes")

print()
print(f"=== Villes atteignables depuis {DEPART} ===")
for k in (3, 5, 10):
    print(f"à {k} étapes ou moins : {len(atteignables(carte, DEPART, k))} villes")

print()
print("=== Après les éboulements ===")
apres = retirer_routes(carte, CHEMIN_COUPURES)
ilots = composantes(apres)
print(f"{apres.nb_routes()} routes restantes, {len(ilots)} îlots, "
      f"de tailles {[len(ilot) for ilot in ilots]}")
for ilot in ilots[1:]:
    print(f"  isolé : {sorted(ilot)}")

print()
print("=== Exemple d'itinéraire ===")
etapes = bfs_etapes(carte, DEPART)
arrivee = max(etapes, key=etapes.get)
trajet = itineraire_etapes(carte, DEPART, arrivee)
print(f"{DEPART} -> {arrivee} : {len(trajet) - 1} routes")
print("  " + " -> ".join(trajet))


def construire_matrice(nb_villes):
    """Matrice d'adjacence V x V, remplie de zéros : une case par couple de villes."""
    return [[0.0] * nb_villes for _ in range(nb_villes)]


print()
print("=== Mémoire : liste d'adjacence ou matrice ===")
nb_villes = len(carte)
_, _, pic_liste = mesurer(charger_carte, CHEMIN_CARTE)
_, _, pic_matrice = mesurer(construire_matrice, nb_villes)
print(f"liste d'adjacence ({nb_villes} + 2 x {carte.nb_routes()} cases) : {pic_liste:.2f} Mo")
print(f"matrice d'adjacence ({nb_villes} x {nb_villes} = {nb_villes ** 2} cases) : {pic_matrice:.2f} Mo")

facteur = NB_VILLES_TOURNOI / nb_villes
estimation_liste = pic_liste * facteur
estimation_matrice = NB_VILLES_TOURNOI ** 2 * OCTETS_PAR_CASE / 1e9
print(f"estimation pour {NB_VILLES_TOURNOI} villes :")
print(f"  liste d'adjacence : environ {estimation_liste:.0f} Mo (proportionnelle à V + E)")
print(f"  matrice d'adjacence : environ {estimation_matrice:.0f} Go (proportionnelle à V x V)")
