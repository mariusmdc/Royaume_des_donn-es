# Jalon J3 · Le marché

## Lancer le jalon

### Définir la clé secrète (à faire à chaque nouvelle session de terminal ou compléter/créer le fichier .env pour utiliser dotenv)

PowerShell (Windows) :
```
$env:CLE_PSEUDO = "une-longue-phrase-secrete"
```

macOS / Linux :
```
export CLE_PSEUDO="une-longue-phrase-secrete"
```

### Lancer le jalon

```
python j3.py
```

Affiche un exemple des index par nom et par type, les 10 butins les plus fréquents, les 3 premières quêtes à distribuer, pseudonymise `joueurs.csv` dans `donnees/joueurs_pseudonymises.csv` (ignoré par git), puis compare le temps de 10 000 recherches par nom dans une liste et dans le dictionnaire.

---

## Complexités

| Fonction | Complexité | Justification |
| --- | --- | --- |
| `index_par_nom` | O(n) | une passe sur la liste, chaque insertion dans un dict est O(1) |
| `index_par_type` | O(n) | une passe sur la liste, chaque `append` dans un defaultdict est O(1) |
| `top_butins` | O(n + k log k) | une passe pour compter (O(n)), `most_common(k)` trie seulement k éléments |
| `FileQuetes.ajouter` | O(log n) | `heappush` remonte l'élément dans le tas, au plus log n comparaisons |
| `FileQuetes.suivante` | O(log n) | `heappop` retire la racine et réorganise le tas en O(log n) |
| `FileQuetes.__len__` | O(1) | Python connaît directement la longueur de la liste du tas |
| `normaliser_email` | O(1) | `strip` et `lower` sur un email de longueur bornée |
| `pseudo` | O(1) | un HMAC-SHA256 sur un email de longueur bornée, puis on garde 16 caractères |
| `cle_depuis_env` | O(1) | une lecture dans `os.environ` (un dictionnaire) |
| `pseudonymiser_fichier` | O(n) | traitement ligne par ligne, HMAC en O(1) par ligne ; le fichier n'est jamais chargé en entier, donc mémoire O(1) |

**Pourquoi `ajouter` et `suivante` sont en O(log n) ?** Un tas est un arbre binaire presque complet de hauteur log n. Ajouter un élément revient à le placer en bas puis à le faire remonter (au plus log n échanges). Retirer la racine revient à mettre le dernier élément à la racine puis à le faire descendre (au plus log n échanges).

---

## Recherche par nom : liste vs dictionnaire

| Méthode | 10 000 recherches | Complexité par recherche |
| --- | --- | --- |
| Liste (parcours linéaire) | 0,91 s | O(n) |
| Dictionnaire (`index_par_nom`) | 0,0003 s | O(1) |

Mesures faites avec `mesurer`, médiane de 3 essais (Python 3.14). Le dictionnaire est environ 3 000 fois plus rapide.

La liste parcourt en moyenne n/2 éléments à chaque recherche. Le dictionnaire calcule un hash de la clé et accède directement à la case correspondante, indépendamment de la taille. Avec 9 864 créatures, une recherche dans la liste fait en moyenne n/2 ≈ 5 000 comparaisons contre une seule pour le dictionnaire. On mesure un écart d'environ 3 000 et non 5 000, car un accès au dictionnaire coûte un peu plus qu'une simple comparaison (calcul du hash). L'ordre de grandeur est le même, et l'écart grandirait encore avec un bestiaire plus grand.

---

## Pourquoi HMAC plutôt que SHA-256 simple ?

Un SHA-256 simple est vulnérable à une **attaque par dictionnaire** : si on dispose d'une liste de candidats (emails courants, noms connus), on peut les hacher un par un et comparer avec les valeurs du fichier. C'est exactement ce que fait `attaque_dictionnaire` de l'exercice 3.4.

Avec HMAC, le calcul dépend d'une **clé secrète** connue seulement du royaume. Même avec la liste complète des emails candidats, un attaquant ne peut pas recalculer les identifiants sans la clé. Le pseudonyme reste stable (même email → même identifiant) mais devient impossible à inverser sans la clé.
