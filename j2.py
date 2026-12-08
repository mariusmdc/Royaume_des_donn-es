"""J2 · Le classement : classe le bestiaire, extrait le top par région, interroge l'index
par niveau et compare le tri fusion maison à sorted()."""
from royaume.bestiaire import charger_bestiaire
from royaume.classement import (danger, tri_fusion, cle_classement, classer,
                                top_k_par_region, tri_comptage_niveau, IndexNiveau)
from royaume.mesures import mesurer

CHEMIN = "donnees/bestiaire.csv"

creatures, rapport = charger_bestiaire(CHEMIN)
print(f"Bestiaire chargé : {len(creatures)} créatures")

# 1. Classement : tri fusion maison et sorted() doivent donner le même résultat
classement_maison = classer(creatures)
classement_python = sorted(creatures, key=cle_classement)
print(f"classer == sorted : {classement_maison == classement_python}")

# 2. Les 3 créatures les plus dangereuses de chaque région (tas)
print()
print("=== Top 3 par région ===")
top_par_region = top_k_par_region(creatures, 3)
for region in sorted(top_par_region):
    noms = ", ".join(f"{c.nom} ({danger(c):.1f})" for c in top_par_region[region])
    print(f"{region:<15} {noms}")

# 3. Index par niveau : recherche d'une tranche de niveaux
print()
print("=== Index par niveau ===")
index = IndexNiveau(creatures)
niveau_min, niveau_max = 40, 45
trouvees = index.creatures_entre(niveau_min, niveau_max)
print(f"Créatures de niveau {niveau_min} à {niveau_max} : {len(trouvees)}")

# 4. Comparaison des tris sur plusieurs tailles de données
print()
print("=== Tri fusion vs sorted() ===")
print(f"{'Taille':>7} {'tri_fusion (s)':>15} {'sorted (s)':>11} {'rapport':>8}")
for taille in (1000, 2000, 4000, len(creatures)):
    echantillon = creatures[:taille]
    _, temps_fusion, _ = mesurer(tri_fusion, echantillon, key=cle_classement)
    _, temps_sorted, _ = mesurer(sorted, echantillon, key=cle_classement)
    print(f"{taille:>7} {temps_fusion:>15.4f} {temps_sorted:>11.4f} {temps_fusion / temps_sorted:>7.1f}x")

# 5. Bonus : tri par comptage sur le niveau
print()
print("=== Bonus : tri par comptage vs sorted() ===")
try:
    resultat_comptage, temps_comptage, _ = mesurer(tri_comptage_niveau, creatures)
    resultat_sorted, temps_sorted, _ = mesurer(sorted, creatures, key=lambda c: c.niveau)
    print(f"identiques : {resultat_comptage == resultat_sorted}")
    print(f"tri_comptage_niveau : {temps_comptage:.4f} s   sorted : {temps_sorted:.4f} s")
except NotImplementedError:
    print("tri_comptage_niveau pas encore écrit")