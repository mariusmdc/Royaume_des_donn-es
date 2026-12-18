## Jalon J5 · La caravane

### Lancer le jalon

```
python j5.py
```

Affiche :
- la carte chargée (`carte.csv` + `villes.csv`) : **300 villes, 373 routes**
- un itinéraire exemple : **Port-Ciel → Clair-Briseval, coût 220,5, 18 routes**. Dijkstra explore 300 villes, A* seulement 145, pour le même coût
- le tableau Dijkstra / A* sur 20 trajets (plus bas)
- un ordre valide pour les 40 quêtes (Q05, Q10, Q11, Q17, Q20… Q38, Q01)
- le cycle de `quetes_cycle.json` : **33 quêtes bloquées**
- la tournée depuis Port-Ciel : **coût 6447,8**, **545 villes** traversées

---

### Complexités

V = villes, E = routes, Q = quêtes, P = prérequis au total.

| Fonction | Complexité | Justification |
| --- | --- | --- |
| `Carte.coordonnees`, `vol_oiseau` | O(1) | accès dictionnaire, un `math.hypot` |
| `charger_carte` | O(V + E) | une lecture de chaque fichier, chaque ligne en O(1) |
| `dijkstra`, `nb_explores_dijkstra`, `itineraire` | O((V + E) log V) | au plus 2E entrées dans le tas, chaque `heappush` / `heappop` coûte O(log V) |
| `a_etoile` | O((V + E) log V) | même coût que Dijkstra au pire, mais il sort bien moins de villes du tas |
| `charger_quetes` | O(Q) | une lecture du JSON |
| `ordre_quetes` | O(Q + P) | Kahn : chaque quête et chaque prérequis traités une fois (+ O(Q log Q) pour trier les quêtes bloquées en cas de cycle) |
| `tournee` | O(Q × (V + E) log V) | un itinéraire par quête |
| `cout_dangereux` (bonus) | O(V + E) | une passe sur les villes, une sur les routes |

Sans tas, Dijkstra chercherait la ville la moins chère parmi toutes en O(V) à chaque étape, soit O(V²). Le tas la donne en O(log V).
---

### Comparaison Dijkstra / A* sur 20 trajets

20 trajets tirés au hasard, les deux algorithmes trouvent toujours le même coût.

| Trajet | Coût | Villes explorées Dijkstra | Villes explorées A* |
| --- | --- | --- | --- |
| Cendrelune → Brisemer | 106,8 | 85 | 45 |
| Valgarde → Rocheroc | 222,6 | 131 | 67 |
| Givreval → Mont-Guégarde | 93,2 | 44 | 19 |
| Rochefleur → Montmont | 151,1 | 153 | 52 |
| Givre-Fortroc → Sombrelys | 56,5 | 32 | 9 |
| Hautmer → Briselys | 183,5 | 136 | 74 |
| Sombre-Fortflamme → Sable-Sablelune | 196,9 | 162 | 84 |
| Brisegarde → Sable-Sablelune | 127,5 | 127 | 33 |
| Pontfleur → Val-Briseval | 112,1 | 56 | 22 |
| Sombre-Étoilechêne → Lacchêne | 178,6 | 199 | 69 |
| Fortmont → Lacbourg | 172,3 | 146 | 67 |
| Rochesel → Sombrebrume | 162,8 | 111 | 52 |
| Lacmont → Sombregarde | 97,5 | 57 | 27 |
| Lac-Rochesel → Sable-Ombregarde | 200,6 | 249 | 89 |
| Port-Ombreval → Givre-Guéroc | 96,3 | 65 | 30 |
| Ombre-Brisesel → Mont-Sombremont | 164,4 | 158 | 44 |
| Givre-Fortroc → Étoile-Pierregarde | 24,8 | 6 | 3 |
| Brise-Bourgdor → Givresel | 152,9 | 167 | 61 |
| Étoilepin → Valombre | 271,0 | 299 | 139 |
| Bourgaube → Givrepin | 52,5 | 15 | 8 |
| **Total** | | **2398** | **994** |
| **Moyenne** | | **120** | **50** |

**Conclusion :** A* explore en moyenne **2,4 fois moins de villes** que Dijkstra, jamais plus, pour le même coût. Dijkstra explore en cercle autour du départ, A* privilégie les villes proches de l'arrivée. Le gain est maximal sur un chemin direct (Brisegarde → Sable-Sablelune : 127 contre 33) et minimal quand il faut un détour (Hautmer → Briselys : 136 contre 74).

---

### Pourquoi le vol d'oiseau ne fait jamais manquer l'optimal

Aucune suite de routes n'est plus courte que la ligne droite : l'estimation **ne surestime jamais** le coût restant (elle est *admissible*). Tant qu'un chemin moins cher existe, ses villes ont une priorité (coût parcouru + vol d'oiseau) plus petite que le coût d'un mauvais chemin vers l'arrivée. A* les sort donc du tas avant l'arrivée, et quand l'arrivée sort, son coût est le minimum. Avec une estimation qui surestime, A* pourrait écarter le bon chemin trop tôt.

---

### Tests effectués

- **Coordonnées** : A (0, 0) et B (3, 4) donnent `vol_oiseau = 5.0`, coordonnées stockées en `float`, `KeyError` si une ville n'en a pas. `charger_carte` avec `villes.csv` : 300 villes, 373 routes, Étoilechêne en `(11.4, 9.8)`.
- **Dijkstra** : l'exemple du sujet (A–B = 5, B–C = 2, A–C = 10) donne `dist["C"] = 7` et le chemin `A, B, C`.
- **`itineraire`, cas particuliers** : départ égal à l'arrivée `(0, [depart])` ; ville inconnue ou arrivée inaccessible (Lacsel, isolée par les éboulements) `(inf, [])`. Port-Ciel → Valval : 151,6 en 14 villes, comme Dijkstra complet.
- **A\*** : 0 écart de coût avec `itineraire` sur les 20 trajets de `j5.py`.
- **Quêtes** : les 40 quêtes passent après leurs prérequis ; `quetes_cycle.json` lève `CycleErreur` (33 quêtes).
- **Erreurs corrigées** : `dijkstra` utilisait `carte[u]` au lieu de `carte.voisins(u)` et ignorait l'arrivée ; `charger_carte` lisait l'en-tête de `villes.csv` comme une ville (il faut `csv.DictReader`).

---

### Le tournoi

`itineraire` utilise Dijkstra avec arrêt à l'arrivée, le plus sûr pour obtenir l'optimal. Sur une carte de test de 100 000 villes, 20 trajets prennent environ 3,5 s.

---

### Défi bonus : `cout_dangereux`

Chaque route coûte sa distance plus la moyenne du danger des régions de ses deux villes (calculé avec `danger` du J2 : de 101 pour Désert-Ocre à 113,4 pour Hautes-Terres).

**L'itinéraire change-t-il ?** Le danger ajouté (environ 100 par route) pèse bien plus que les distances (environ 10), donc la caravane préfère les chemins qui ont le moins de routes et évite un peu les Hautes-Terres. Sur nos 20 trajets, 1 change de chemin. Port-Ciel → Clair-Briseval garde son chemin, mais passe de 220,5 à 2093,4.
