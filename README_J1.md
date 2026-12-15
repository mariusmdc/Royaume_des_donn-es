# Jalon J1 · Le bestiaire

## Lancer le jalon :

Commande à exécuter :

```
python j1.py
```

Affiche le rapport de nettoyage, puis le temps et le pic mémoire de chaque étape.

### Règles de nettoyage :

- **Ligne rejetée** : nom ou type vide, ou niveau qui n'est pas un entier compris entre 1 et 100.
- **Doublon** : deux lignes avec le même nom (sans tenir compte des majuscules, « Morzinfa » = « morzinfa ») et le même type. On garde la première occurrence du fichier.
- **Statistique (pv, attaque, défense, vitesse) manquante ou hors bornes** : remplacée par la médiane de cette statistique chez les créatures du même type. Si le type n'a aucune valeur connue, on prend la médiane de toutes les créatures. La médiane est choisie plutôt que la moyenne car elle n'est pas faussée par les valeurs extrêmes.
- **Région manquante ou inconnue** : les régions mal écrites (minuscules, espaces) sont d'abord corrigées vers l'une des 8 régions officielles. Si elle reste inconnue, elle est remplacée par la région la plus fréquente chez les créatures du même type : c'est la valeur la plus probable pour cette créature.
- **Butin manquant** : remplacé par le butin le plus fréquent chez les créatures du même type, pour la même raison.
- **Puissance vide** : gardée à `None`, car c'est elle qu'on apprendra à prédire plus tard.

### Rapport de nettoyage :

| Correction | Nombre |
| --- | --- |
| lignes brutes | 10 250 |
| lignes rejetées | 140 |
| doublons supprimés | 246 |
| statistiques remplacées | 973 |
| régions remplacées | 91 |
| butins remplacés | 333 |
| puissances inconnues (gardées) | 2 953 |
| **créatures finales** | **9 864** |

### Complexités :

| Fonction | Complexité | Justification |
| --- | --- | --- |
| `charger_brut` | O(n) | une seule lecture du fichier, ligne par ligne |
| `nettoyer_ligne` | O(1) | nombre fixe de colonnes à traiter |
| `nettoyer` | O(n log n) | chaque étape parcourt la liste une fois en O(n) (dictionnaires : accès en O(1)), mais le calcul des médianes trie les valeurs de chaque type, soit O(n log n) au total |
| `charger_bestiaire` | O(n log n) | `charger_brut` (O(n)) puis `nettoyer` (O(n log n)) |

### Mesures (portable, Python 3.14) :

Chaque mesure a été lancée 5 fois ; on donne la médiane des 5 essais (les écarts entre essais sont inférieurs à 0,01 s).

| Étape | Lignes | Temps | Pic mémoire |
| --- | --- | --- | --- |
| chargement | 10 250 | 0,020 s | 7,1 Mo |
| nettoyage | 9 864 | 0,103 s | 7,0 Mo |
| total (`charger_bestiaire`) | 9 864 | 0,122 s | 13,9 Mo |
