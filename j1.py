from royaume.bestiaire import charger_bestiaire, charger_brut, nettoyer
from royaume.mesures import mesurer

CHEMIN = "donnees/bestiaire.csv"

# Mesure de chaque étape séparément (pour le tableau du README)
lignes, t_charg, m_charg = mesurer(charger_brut, CHEMIN)
(creatures, rapport), t_net, m_net = mesurer(nettoyer, lignes)

# Mesure de la fonction complète
_, t_tot, m_tot = mesurer(charger_bestiaire, CHEMIN)

print("Rapport de nettoyage :")
for cle, valeur in rapport.items():
    print(f"  {cle} : {valeur}")

print("\n| Étape | Lignes | Temps | Pic mémoire |")
print("| --- | --- | --- | --- |")
print(f"| chargement | {len(lignes)} | {t_charg:.3f} s | {m_charg:.1f} Mo |")
print(f"| nettoyage | {len(creatures)} | {t_net:.3f} s | {m_net:.1f} Mo |")
print(f"| total | {len(creatures)} | {t_tot:.3f} s | {m_tot:.1f} Mo |")
