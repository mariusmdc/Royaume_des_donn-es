# Jalon J1 · Le bestiaire

## Lancer le jalon :

Commande à executer :

```
python3 j1.py
```

### Règles de nettoyage :

- Une ligne est rejetée si son nom ou son type est vide, ou si son niveau n'est pas un entier compris entre 1 et 100.
- Doublon : deux lignes avec le même nom. On garde la première occurrence du fichier.
- Statistique (pv, attaque, défense, vitesse) manquante ou hors bornes : elle est remplacée par la médiane de ce stat pour le même type de créature (0 si le type n'a aucune valeur valide).
- Région inconnue : mise à `None`
- Butin vide ou puissance vide : gardés, mis à `None`.

### Complexités :

| Fonction | Complexité | Justification |
| --- | --- | --- |
| `charger_brut` | O(n) | une seule lecture du fichier |
| `nettoyer_ligne` | O(1) | nombre fixe de colonnes à traiter |
| `nettoyer` | |  |
| `charger_bestiaire` | | `charger_brut` puis `nettoyer` |

### Mesures (portable, Python 3.14) :

| Étape | Lignes | Temps | Pic mémoire |
| --- | --- | --- | --- |
| chargement | 10 250 | 0,03 s | 7,1 Mo |
| nettoyage | 9 939 | 0,13 s | 5,1 Mo |
| total (`charger_bestiaire`) | 9 939 | 0,15 s | 12,1 Mo |

Rapport de nettoyage : 140 lignes rejetées, 171 doublons, 982 statistiques remplacées.