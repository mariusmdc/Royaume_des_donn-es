## Jalon J2 · Le classement

### Lancer le jalon

```
python3 j2.py
```

Affiche la créature la plus dangereuse de chaque région, puis le nombre de créatures
d'une tranche de niveaux (ex. 40 à 45), puis le tableau de comparaison des tris.
Le tri maison et `sorted()` donnent le même classement (vérifié par un `assert`).

### Complexités

| Fonction | Complexité | Justification |
| --- | --- | --- |
| `premiere_position` / `position_apres` | O(log n) | l'intervalle de recherche est coupé en deux à chaque tour |
| `compter` | O(log n) | deux dichotomies, puis une soustraction |
| `danger`, `cle_classement` | O(1) | quelques opérations arithmétiques, ou un tuple |
| `tri_fusion` | O(n log n) | log n niveaux de découpage, chacun fusionné en O(n) ; mémoire O(n) |
| `classer` | O(n log n) | un `tri_fusion` avec la clé `cle_classement` |
| `top_k_par_region` | O(n log k) | chaque créature est ajoutée à un tas de taille ≤ k (O(log k)) |
| `IndexNiveau.__init__` | O(n log n) | un seul tri, fait à la construction |
| `IndexNiveau.creatures_entre` | O(log n + k) | deux dichotomies, puis copie de la tranche |
| `tri_comptage_niveau` (bonus) | O(n + m), m = 100 | une passe de rangement dans les cases, une passe de lecture |

**Pourquoi un tas pour le top 20 ?** Trier toute la liste coûterait O(n log n) alors qu'on
ne garde que 20 créatures par région. Avec un tas-min de taille k, la moins dangereuse
est toujours à la racine : quand le tas dépasse k éléments, on la retire en O(log k).
Comme k = 20, log k est petit (environ 4), et on ne garde en mémoire que k créatures par région.

**Pourquoi `creatures_entre` est en O(log n + k) ?** La liste est triée par niveau une
seule fois. Deux dichotomies (O(log n)) donnent le début et la fin de la tranche, puis
on copie les k créatures situées entre les deux (O(k)). On ne parcourt jamais
les n créatures.

### Comparaison tri fusion / `sorted()`

La mesure a été faite en plusieurs fois lors des tests et en moyenne on obtient :



| Taille | `tri_fusion` | `sorted()` | Rapport |
| --- | --- | --- | --- |
| 1 000 | 0,0046 s | 0,0005 s | 8,5x |
| 2 000 | 0,0109 s | 0,0017 s | 6,6x |
| 4 000 | 0,0716 s | 0,0028 s | 26,0x |
| 9 864 | 0,1014 s | 0,0061 s | 16,6x |

(Mesures faites avec `mesurer`, sur la machine/version de Python utilisée.)

Les deux sont en O(n log n), donc l'écart est un facteur constant. `sorted()` utilise
Timsort, écrit en C, et profite des parties déjà triées. Mon tri fusion est écrit en
Python : chaque appel récursif, chaque copie de liste et chaque appel à `key` coûte
beaucoup plus cher.