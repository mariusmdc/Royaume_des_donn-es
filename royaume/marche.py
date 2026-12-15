"""J3 · Le marché : hachage, comptage, file de priorité, pseudonymisation.
"""
import csv
import hashlib
import heapq
import hmac
import itertools
import os
from collections import Counter, defaultdict
from dotenv import load_dotenv

load_dotenv()

class TableHachage:
    """Table de hachage à chaînage (exercice 3.1)."""

    def __init__(self, m=8):
        raise NotImplementedError('J3 : à compléter')

    def put(self, cle, valeur):
        raise NotImplementedError('J3 : à compléter')

    def get(self, cle):
        raise NotImplementedError('J3 : à compléter')

    def __contains__(self, cle):
        raise NotImplementedError('J3 : à compléter')

    def __len__(self):
        raise NotImplementedError('J3 : à compléter')

    def plus_longue_chaine(self):
        raise NotImplementedError('J3 : à compléter')

def index_par_nom(creatures):
    """dict nom -> créature. à construire par recherche."""
    return {c.nom: c for c in creatures}

def index_par_type(creatures):
    """defaultdict type -> liste de créatures."""
    index = defaultdict(list)
    for c in creatures:
        index[c.type].append(c)
    return index

def top_butins(creatures, k=10):
    """Les k butins les plus fréquents : [(butin, nombre),...]."""
    compteur = Counter(c.butin for c in creatures if c.butin)
    return compteur.most_common(k)
 






class FileQuetes:
    """Quêtes servies par urgence (1 = la plus urgente), puis récompense décroissante
puis ordre d'arrivée. ajouter et suivante."""

    def __init__(self):
        self.tas = []                               
        self.numero_arrivee = itertools.count()

    def ajouter(self, quete):
        priorite = (quete["urgence"], -quete["recompense"], next(self.numero_arrivee))
        heapq.heappush(self.tas, (priorite, quete))

    def suivante(self):
        priorite, quete = heapq.heappop(self.tas)
        return quete                                

    def __len__(self):
        return len(self.tas)    







def normaliser_email(email):
    return email.lower().strip()

def pseudo(email, cle):
    """Pseudonyme stable : HMAC-SHA256 de l'email normalisé, 16 caractères."""
    return hmac.new(
        cle, normaliser_email(email).encode(), hashlib.sha256
    ).hexdigest()[:16]

def cle_depuis_env(nom='CLE_PSEUDO'):
    """La clé vit dans une variable d'environnement, jamais dans git."""
    if nom not in os.environ:
        raise KeyError(
            f"La clé {nom} est manquante variables d'environnement."
        )
    return os.environ[nom].encode('utf-8')

def pseudonymiser_fichier(entree, sortie, cle, colonne='email', retirer=('pseudo',)):
    """Remplace la colonne email par id_joueur = pseudo(email) et retire les
colonnes de retirer. En flux.
Renvoie le nombre de lignes écrites."""
    with open(entree, encoding="utf-8", newline="") as f_in, \
            open(sortie, "w", encoding="utf-8", newline="") as f_out:

        lecteur = csv.DictReader(f_in)
        colonnes = ["id_joueur" if c == colonne else c
                    for c in lecteur.fieldnames if c not in retirer]

        ecrivain = csv.DictWriter(f_out, fieldnames=colonnes)
        ecrivain.writeheader()

        nb_lignes = 0
        for ligne in lecteur:
            nouvelle = {c: ligne[c] for c in colonnes if c != "id_joueur"}
            nouvelle["id_joueur"] = pseudo(ligne[colonne], cle)
            ecrivain.writerow(nouvelle)
            nb_lignes += 1

    return nb_lignes

def attaque_dictionnaire(chemin_hache, candidats):
    """Exercice 3.4 : retrouve les emails hachés en sha256 sans secret."""
    raise NotImplementedError('J3 : à compléter')
