from royaume.bestiaire import charger_bestiaire
from royaume.marche import (index_par_nom, index_par_type, top_butins, FileQuetes,
                            cle_depuis_env, pseudonymiser_fichier)
from royaume.mesures import mesurer

creatures, _ = charger_bestiaire("donnees/bestiaire.csv")
