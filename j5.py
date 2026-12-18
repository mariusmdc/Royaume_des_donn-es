import random

from royaume.carte import (charger_carte, itineraire, a_etoile, nb_explores_dijkstra)
from royaume.quetes import (charger_quetes, ordre_quetes, tournee, CycleErreur)

DEPART = "Port-Ciel"
NB_TRAJETS = 20

carte = charger_carte("donnees/carte.csv", "donnees/villes.csv")
print(f"Carte chargée : {len(carte)} villes, {carte.nb_routes()} routes")

print()
print("=== Exemple d'itinéraire le moins cher ===")
ARRIVEE_EXEMPLE = "Clair-Briseval"
cout_exemple, trajet_exemple = itineraire(carte, DEPART, ARRIVEE_EXEMPLE)
print(f"{DEPART} -> {ARRIVEE_EXEMPLE} : coût {cout_exemple:.1f}, {len(trajet_exemple) - 1} routes")
print("  " + " -> ".join(trajet_exemple))
print(f"villes explorées : Dijkstra {nb_explores_dijkstra(carte, DEPART, ARRIVEE_EXEMPLE)}, "
      f"A* {a_etoile(carte, DEPART, ARRIVEE_EXEMPLE)[2]}")

print()
print("=== Dijkstra contre A* sur 20 trajets ===")
random.seed(0)
villes = carte.villes()
total_dijkstra = 0
total_a_etoile = 0
couts_differents = 0
for _ in range(NB_TRAJETS):
    depart, arrivee = random.sample(villes, 2)
    nb_d = nb_explores_dijkstra(carte, depart, arrivee)
    cout, _chemin, nb_a = a_etoile(carte, depart, arrivee)
    if abs(cout - itineraire(carte, depart, arrivee)[0]) > 1e-9:
        couts_differents += 1
    print(f"{depart:<20} {arrivee:<20} {cout:>7.1f} {nb_d:>5} {nb_a:>5}")
    total_dijkstra += nb_d
    total_a_etoile += nb_a
print(f"total : Dijkstra {total_dijkstra}, A* {total_a_etoile}")
print(f"trajets où A* n'a pas le même coût que Dijkstra : {couts_differents}")

print()
print("=== Ordre des quêtes ===")
quetes = charger_quetes("donnees/quetes.json")
ordre = ordre_quetes(quetes)
print(f"{len(ordre)} quêtes, les 5 premières : {ordre[:5]}")
try:
    ordre_quetes(charger_quetes("donnees/quetes_cycle.json"))
except CycleErreur as e:
    print(f"cycle détecté : {len(e.bloquees)} quêtes bloquées : {e.bloquees}")

print()
print("=== Tournée depuis Port-Ciel ===")
cout_total, parcours = tournee(carte, quetes, ordre, DEPART)
print(f"coût total : {cout_total:.1f}, {len(parcours)} villes traversées")
