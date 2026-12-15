"""J3 · Le marché : index, inventaire des butins, file des quêtes, pseudonymisation
des joueurs, et comparaison recherche dans une liste / dans un dictionnaire."""
import json
import random
import statistics

from royaume.bestiaire import charger_bestiaire
from royaume.marche import (index_par_nom, index_par_type, top_butins, FileQuetes,
                            cle_depuis_env, pseudonymiser_fichier)
from royaume.mesures import mesurer
import random
import time

NB_RECHERCHES = 10_000
NB_ESSAIS = 3

creatures, _ = charger_bestiaire("donnees/bestiaire.csv")
<<<<<<< HEAD

# Mesure liste vs dictionnaire
noms = [c.nom for c in creatures]
index = index_par_nom(creatures)
echantillon = random.choices(noms, k=10_000)

debut = time.perf_counter()
for nom in echantillon:
    next((c for c in creatures if c.nom == nom), None)
t_liste = time.perf_counter() - debut

debut = time.perf_counter()
for nom in echantillon:
    index.get(nom)
t_dict = time.perf_counter() - debut

print(f"Liste  : {t_liste:.3f} s")
print(f"Dict   : {t_dict:.3f} s")
print(f"Rapport: x{t_liste/t_dict:.0f}")
=======
print(f"Bestiaire chargé : {len(creatures)} créatures")

# 1. Index par nom et par type
print()
print("=== Index ===")
par_nom = index_par_nom(creatures)
par_type = index_par_type(creatures)
print(f"index_par_nom['Graquen'].type : {par_nom['Graquen'].type}")
print(f"nombre de golems : {len(par_type['golem'])}")
print(f"nombre de types : {len(par_type)}")

# 2. Inventaire des butins
print()
print("=== Top 10 des butins ===")
for butin, nombre in top_butins(creatures, 10):
    print(f"{butin:<12} {nombre}")

# 3. File des quêtes
print()
print("=== File des quêtes ===")
with open("donnees/quetes.json", encoding="utf-8") as fichier:
    quetes = json.load(fichier)
file_quetes = FileQuetes()
for quete in quetes:
    file_quetes.ajouter(quete)
print(f"{len(file_quetes)} quêtes dans la file, les 3 premières à confier :")
for _ in range(3):
    quete = file_quetes.suivante()
    print(f"  {quete['id']}  urgence {quete['urgence']}  {quete['recompense']:>4} po  {quete['titre']}")

# 4. Pseudonymisation des joueurs (la clé vient de la variable d'environnement CLE_PSEUDO)
print()
print("=== Pseudonymisation ===")
cle = cle_depuis_env()
nb_lignes = pseudonymiser_fichier("donnees/joueurs.csv", "donnees/joueurs_pseudonymises.csv", cle)
print(f"{nb_lignes} joueurs écrits dans donnees/joueurs_pseudonymises.csv")


# 5. 10 000 recherches par nom : dans la liste, puis dans le dictionnaire
def recherche_liste(creatures, noms):
    """Pour chaque nom, parcourt la liste jusqu'à trouver la créature : O(n) par recherche."""
    for nom in noms:
        for creature in creatures:
            if creature.nom == nom:
                break


def recherche_dict(index, noms):
    """Pour chaque nom, accès direct dans le dictionnaire : O(1) par recherche."""
    for nom in noms:
        index[nom]


random.seed(0)
noms_cherches = [random.choice(creatures).nom for _ in range(NB_RECHERCHES)]

temps_liste = [mesurer(recherche_liste, creatures, noms_cherches)[1] for _ in range(NB_ESSAIS)]
temps_dict = [mesurer(recherche_dict, par_nom, noms_cherches)[1] for _ in range(NB_ESSAIS)]
mediane_liste = statistics.median(temps_liste)
mediane_dict = statistics.median(temps_dict)

print()
print(f"=== {NB_RECHERCHES} recherches par nom (médiane de {NB_ESSAIS} essais) ===")
print(f"liste        : {mediane_liste:.4f} s")
print(f"dictionnaire : {mediane_dict:.4f} s")
print(f"le dictionnaire est {mediane_liste / mediane_dict:.0f} fois plus rapide")
>>>>>>> df61ff3ce2a2928a636a5ca4d351ff1bf2ff8996
