"""J1 · Le bestiaire : charge et nettoie le bestiaire, puis affiche le rapport et les mesures."""
from royaume.bestiaire import charger_bestiaire, charger_brut, nettoyer
from royaume.mesures import mesurer

CHEMIN = "donnees/bestiaire.csv"

# Mesure de chaque étape séparément, puis de la chaîne complète
lignes, t_chargement, m_chargement = mesurer(charger_brut, CHEMIN)
_, t_nettoyage, m_nettoyage = mesurer(nettoyer, lignes)
(creatures, rapport), t_total, m_total = mesurer(charger_bestiaire, CHEMIN)

print("=== Rapport de nettoyage ===")
for cle, valeur in rapport.items():
    print(f"{cle:<22} {valeur}")

print()
print("=== Mesures ===")
print(f"{'Étape':<20} {'Lignes':>8} {'Temps (s)':>10} {'Pic (Mo)':>9}")
print(f"{'chargement':<20} {len(lignes):>8} {t_chargement:>10.3f} {m_chargement:>9.1f}")
print(f"{'nettoyage':<20} {len(creatures):>8} {t_nettoyage:>10.3f} {m_nettoyage:>9.1f}")
print(f"{'total':<20} {len(creatures):>8} {t_total:>10.3f} {m_total:>9.1f}")
