## Jalon J4 · La carte

### Lancer le jalon

```
python j4.py
```

Affiche :
- le nombre de villes et de routes de `carte.csv` : **300 villes, 373 routes** ;
- le nombre de villes atteignables depuis Port-Ciel : **15 villes à 3 étapes ou moins, 41 à 5 étapes ou moins, 171 à 10 étapes ou moins** ;
- les îlots après les éboulements (`routes_coupees.csv`, 11 routes coupées, il en reste 362) : **4 îlots**, de 291, 4, 4 et 1 villes. Les villes coupées du reste du royaume sont :
  - îlot 1 : Brisemer, Clairgarde, Lacbrume, Sable-Sombreroc ;
  - îlot 2 : Bourg-Valbrume, Brisebrume, Guéchêne, Montmont ;
  - ville totalement isolée : Lacsel ;
- un exemple d'itinéraire : Port-Ciel → Clair-Briseval, la ville la plus éloignée de la capitale, en **18 routes** (Port-Ciel → Sombreval → Fortmer → Val-Briseval → … → Valgarde → Clair-Briseval) ;
- la mémoire occupée par la liste d'adjacence et par la matrice d'adjacence.

---

### Complexités

V = nombre de villes, E = nombre de routes.

| Fonction | Complexité | Justification |
| --- | --- | --- |
| `Carte.ajouter_ville` | O(1) | une insertion dans un dictionnaire |
| `Carte.ajouter_route` | O(1) | deux `append`, un dans chaque sens |
| `Carte.voisins` | O(1) | accès direct dans le dictionnaire (renvoie la liste existante) |
| `Carte.villes` | O(V) | copie la liste des noms de villes |
| `Carte.nb_routes`, `len`, `in` | O(1) | compteur tenu à jour / accès au dictionnaire |
| `charger_carte` | O(E) | une seule lecture du fichier, chaque route ajoutée en O(1) |
| `retirer_routes` | O(V + E) | une passe sur les villes, puis une passe sur toutes les routes ; tester si une route est coupée se fait en O(1) grâce à un `set` |
| `bfs_etapes` | O(V + E) | chaque ville entre une seule fois dans la file, chaque route est examinée deux fois (une par sens) ; `deque.popleft()` est en O(1) |
| `atteignables` | O(V + E) | un BFS complet, puis un filtre sur au plus V villes |
| `chemin` | O(V) | on remonte les parents, au plus V villes |
| `itineraire_etapes` | O(V + E) | un BFS qui note le parent de chaque ville, puis `chemin` en O(V) |
| `composantes` | O(V + E) + O(V log V) | un BFS lancé depuis chaque ville pas encore vue : au total, chaque ville et chaque route ne sont visitées qu'une fois ; le tri final des îlots coûte au plus O(V log V) |

**Pourquoi un BFS donne le plus court chemin en nombre de routes ?** Le BFS explore les villes par « couches » : d'abord celles à 1 route du départ, puis celles à 2 routes, etc. La première fois qu'il atteint une ville, c'est donc forcément par le chemin qui emprunte le moins de routes.

---

### Mémoire : liste d'adjacence ou matrice d'adjacence

Mesures faites par `j4.py` avec `mesurer` (pic mémoire de `tracemalloc`, Python 3.14), sur la carte de 300 villes et 373 routes. Le résultat est identique d'un lancement à l'autre.

| Représentation | Nombre de cases | Mémoire mesurée |
| --- | --- | --- |
| Liste d'adjacence | V + 2E = 300 + 746 | 0,29 Mo |
| Matrice d'adjacence | V × V = 90 000 | 0,74 Mo |

La liste ne stocke que les routes qui existent : sa taille est en O(V + E). La matrice réserve une case pour **chaque couple de villes**, même quand il n'y a pas de route entre elles : sa taille est en O(V²). Ici, sur 90 000 cases, seules 746 contiennent une route ; tout le reste est rempli de zéros.

**Estimation pour 100 000 villes** (environ 333 fois plus de villes, avec à peu près le même nombre de routes par ville) :
- **matrice** : 100 000 × 100 000 = 10 milliards de cases. En Python, chaque case d'une liste occupe au moins 8 octets, soit **environ 80 Go**. C'est impossible à tenir en mémoire sur un ordinateur normal ;
- **liste d'adjacence** : elle grandit proportionnellement à V + E, soit environ 0,29 Mo × 333 ≈ **96 Mo**. C'est tout à fait raisonnable.

C'est pour cela que la carte est stockée en liste d'adjacence : le tournoi se jouera sur une carte beaucoup plus grande.
