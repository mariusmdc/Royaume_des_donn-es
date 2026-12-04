from royaume.bestiaire import charger_bestiaire,charger_brut,nettoyer
from royaume.mesures import mesurer

lignes = charger_brut("donnees/bestiaire.csv")
(creatures, rapport), secondes, pic_mo = mesurer(nettoyer, lignes)

print(len(lignes))       # lignes brutes (10250)
print(len(creatures))    # lignes après nettoyage
print(rapport)           # {'lignes_brutes', 'rejetees', 'doublons', 'none_remplaces'}