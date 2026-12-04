from royaume.bestiaire import charger_bestiaire
from royaume.mesures import mesurer

(creatures, rapport), secondes, pic_mo = mesurer(charger_bestiaire, "donnees/bestiaire.csv")

# print(creatures, rapport)
print(secondes)
print(pic_mo)