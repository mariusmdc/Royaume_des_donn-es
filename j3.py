from royaume.bestiaire import charger_bestiaire
from royaume.marche import (index_par_nom, index_par_type, top_butins, FileQuetes,
                            cle_depuis_env, pseudonymiser_fichier)
from royaume.mesures import mesurer
import random
import time

creatures, _ = charger_bestiaire("donnees/bestiaire.csv")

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
