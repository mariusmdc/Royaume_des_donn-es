## Jalon J5 · La caravane

### Lancer le jalon

```
python j5.py
```

Affiche :
- la carte chargée avec ses coordonnées (`carte.csv` + `villes.csv`) : **300 villes, 373 routes** ;
- un exemple d'itinéraire le moins cher : **Port-Ciel → Clair-Briseval, coût 220,5, en 18 routes** (Port-Ciel → Sombreval → Fortmer → Val-Briseval → … → Valgarde → Clair-Briseval). Dijkstra et A* trouvent le même coût, mais Dijkstra explore **300 villes** et A* seulement **145** ;
- le tableau du nombre de villes explorées par Dijkstra et par A* sur 20 trajets (voir plus bas) ;
- un ordre valide pour les 40 quêtes de `quetes.json`, qui commence par Q05, Q10, Q11, Q17, Q20… et finit par Q38, Q01 ;
- le cycle détecté dans `quetes_cycle.json` : **33 quêtes bloquées** (celles du cycle et toutes celles qui en dépendent) ;
- la tournée complète de la caravane depuis Port-Ciel : **coût total 6447,8**, en passant par **545 villes**.

---

### Complexités

V = nombre de villes, E = nombre de routes, Q = nombre de quêtes, P = nombre total de prérequis.

| Fonction | Complexité | Justification |
| --- | --- | --- |
| `Carte.coordonnees` | O(1) | accès direct dans un dictionnaire |
| `charger_carte` | O(V + E) | une lecture de `villes.csv` (une ville = O(1)), puis une lecture de `carte.csv` (une route = O(1)) |
| `dijkstra` | O((V + E) log V) | chaque route peut ajouter une entrée dans le tas (au plus 2E entrées), et chaque `heappush` / `heappop` coûte O(log V) ; les entrées dépassées sont ignorées en O(1) |
| `vol_oiseau` | O(1) | un seul calcul avec `math.hypot` |
| `a_etoile` | O((V + E) log V) | même travail que Dijkstra au pire ; en pratique il sort beaucoup moins de villes du tas, car il va vers l'arrivée |
| `nb_explores_dijkstra` | O((V + E) log V) | c'est Dijkstra avec arrêt à l'arrivée, qui compte les villes sorties du tas |
| `itineraire` | O((V + E) log V) | un Dijkstra avec arrêt à l'arrivée, puis `chemin` en O(V) |
| `charger_quetes` | O(Q) | une lecture du JSON, puis chaque quête est rangée dans le dictionnaire en O(1) |
| `ordre_quetes` | O(Q + P) | algorithme de Kahn : chaque quête entre une seule fois dans la file, chaque prérequis est traité une seule fois ; en cas de cycle, le tri des quêtes bloquées ajoute O(Q log Q) |
| `tournee` | O(Q × (V + E) log V) | un calcul d'itinéraire par quête |
| `cout_dangereux` (bonus) | O(V + E) | une passe sur les villes, puis une passe sur les routes |

**Pourquoi Dijkstra avec un tas est en O((V + E) log V) ?** Sans tas, il faudrait chercher à chaque étape la ville la moins chère parmi toutes les villes, soit O(V) à chaque fois, donc O(V²) au total. Le tas donne directement la ville la moins chère en O(log V). Sur une carte où chaque ville n'a que quelques routes (E proche de V), c'est beaucoup plus rapide : c'est indispensable pour la carte de 100 000 villes du tournoi.

---

### Comparaison Dijkstra / A* sur 20 trajets

20 trajets tirés au hasard sur `carte.csv`. Les deux algorithmes trouvent **toujours le même coût**, qui est le coût minimal.

| Trajet | Coût | Villes explorées Dijkstra | Villes explorées A* |
| --- | --- | --- | --- |
| Clair-Pontaube → Boisrive | 176,4 | 120 | 49 |
| Lacroc → Lac-Cendreombre | 189,3 | 237 | 67 |
| Haut-Portpin → Fort-Étoilebourg | 310,3 | 269 | 193 |
| Clair-Boisfleur → Étoile-Bourgvent | 246,1 | 229 | 101 |
| Cendre-Valsel → Roc-Noir | 41,1 | 16 | 6 |
| Bourg-Lacdor → Bourg-Cendregarde | 270,5 | 257 | 160 |
| Cendregarde → Haut-Hautlys | 113,7 | 106 | 25 |
| Hautlune → Sombrelys | 151,8 | 119 | 53 |
| Boissel → Étoile-Sombredor | 85,0 | 60 | 15 |
| Gué-Rocheflamme → Étoile-Bourgvent | 135,1 | 142 | 40 |
| Portrive → Haut-Pierregarde | 156,1 | 177 | 52 |
| Sable-Fortval → Lacval | 245,8 | 207 | 104 |
| Bois-Sablevent → Givre-Boismont | 221,5 | 254 | 92 |
| Roc-Noir → Ombremont | 32,7 | 9 | 4 |
| Lacval → Fortval | 153,8 | 183 | 57 |
| Haut-Briseval → Ombregarde | 222,3 | 263 | 132 |
| Clair-Boisfleur → Cendregarde | 144,5 | 116 | 49 |
| Pontflamme → Cendremer | 124,1 | 88 | 26 |
| Pierredor → Pierre-Cendremer | 156,1 | 162 | 36 |
| Laclune → Bourgval | 133,6 | 66 | 26 |
| **Total** | | **3080** | **1287** |
| **Moyenne** | | **154** | **64** |

**Conclusion :** A* explore en moyenne **2,4 fois moins de villes** que Dijkstra, et jamais plus sur ces 20 trajets, tout en trouvant le même coût. Dijkstra explore « en cercle » autour du départ, dans toutes les directions, alors que A* privilégie les villes qui se rapprochent de l'arrivée. Le gain est le plus fort quand le chemin est assez direct (Cendregarde → Haut-Hautlys : 106 contre 25), et le plus faible quand il faut faire un grand détour (Haut-Portpin → Fort-Étoilebourg : 269 contre 193).

---

### Pourquoi la distance à vol d'oiseau ne fait jamais manquer le chemin optimal

La ligne droite est le plus court chemin possible entre deux points : aucune suite de routes ne peut être plus courte que la distance à vol d'oiseau. L'estimation de A* **ne surestime donc jamais** le coût qui reste à parcourir (on dit qu'elle est *admissible*).

Conséquence : tant qu'un chemin moins cher existe, la priorité (coût parcouru + vol d'oiseau) de ses villes reste plus petite que le coût du mauvais chemin vers l'arrivée. A* les sort donc du tas avant de sortir l'arrivée, et quand l'arrivée sort enfin du tas, son coût est forcément le minimum.

Si l'estimation surestimait la distance restante, A* pourrait écarter le bon chemin trop tôt et renvoyer un chemin plus cher. Au tournoi, un tel trajet vaudrait 0.

**Remarque sur les données :** à cause des coordonnées arrondies à un chiffre après la virgule, 3 routes sont très légèrement plus courtes que la ligne droite (par exemple 12,7 contre 12,704). Notre A* accepte de ressortir une ville du tas si on lui trouve ensuite un coût plus petit : il reste optimal même dans ce cas. Nous l'avons vérifié sur les **90 000 trajets possibles** de la carte : A* trouve toujours le même coût que Dijkstra.

---

### Le tournoi

`itineraire` utilise Dijkstra avec arrêt à l'arrivée : c'est l'algorithme le plus sûr pour obtenir le chemin optimal. Elle traite les cas particuliers : `(0, [depart])` si le départ est l'arrivée, `(math.inf, [])` si l'arrivée est inaccessible ou si une ville est inconnue. Sur une carte de test de 100 000 villes, 20 trajets prennent environ 3,5 s (limite du tournoi : 60 s).

---

### Défi bonus : `cout_dangereux`

Chaque route coûte sa distance plus la moyenne du danger des régions de ses deux villes (danger moyen des créatures de chaque région, calculé avec `danger` du J2 : de 101 pour Désert-Ocre à 113,4 pour Hautes-Terres).

**L'itinéraire le moins cher change-t-il ?** Parfois. Le danger ajouté (environ 100 par route) pèse bien plus que les distances (environ 10 par route) : la caravane préfère alors les chemins qui empruntent **le moins de routes possible**, et évite un peu les Hautes-Terres, la région la plus dangereuse. Sur nos 20 trajets, 1 trajet change de chemin ; Port-Ciel → Clair-Briseval garde le même chemin, mais son coût passe de 220,5 à 2093,4.
