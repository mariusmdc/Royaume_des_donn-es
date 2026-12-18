"""J6 · L'oracle : régression linéaire avec NumPy et scikit-learn, comme en cours.

descente_gradient est fournie complète : utilisez-la, ne la réécrivez pas.
"""
import numpy as np
from sklearn.linear_model import LinearRegression, SGDRegressor
from sklearn.metrics import mean_squared_error, r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
COLONNES_ORACLE = ('niveau', 'pv', 'attaque', 'defense', 'vitesse')

def colonne(creatures, nom):
    """Valeurs d'un attribut des créatures, en tableau NumPy de float."""
    return np.array([getattr(c, nom) for c in creatures], dtype=float)

def regression_simple(x, y):
    """Droite des moindres carrés y ≈ a × x + b, calculée par np.polyfit(x, y, 1).
Renvoie (a, b)."""
    if np.var(x) == 0:
        raise ValueError("toutes les valeurs de x sont égales : aucune droite n'est meilleure qu'une autre")
    a, b = np.polyfit(x, y, 1)
    return float(a), float(b)

def normaliser(x, mu=None, sigma=None):
    """Centre et réduit : (x - mu) / sigma. Sans mu ni sigma, ils sont calculés sur x
(np.mean, np.std). Renvoie (x_normalise, mu, sigma)."""
    if mu is None:
        mu = np.mean(x)
    if sigma is None:
        sigma = np.std(x)
    x_normalise = (x - mu) / sigma
    return x_normalise, mu, sigma

def descente_gradient(x, y, eta=0.1, iters=1000):
    """Fournie : descente de gradient (avec NumPy) sur une variable x normalisée.
Renvoie (a, b, pertes), où pertes est la liste de la MSE à chaque tour."""
    a = b = 0.0
    pertes = []
    for _ in range(iters):
        d = y - (a * x + b)
        pertes.append(float(np.mean(d ** 2)))
        a += eta * 2 * np.mean(x * d)
        b += eta * 2 * np.mean(d)
    return (float(a), float(b), pertes)

def rmse(y, pred):
    """Erreur typique, dans l'unité de y : root_mean_squared_error de scikit-learn."""
    return root_mean_squared_error(y, pred)

def r2(y, pred):
    """R² : 1 parfait, 0 pas mieux que prédire la moyenne (r2_score de scikit-learn)."""
    return r2_score(y, pred)

def separer(n, ratio=0.8, seed=0):
    """Indices train / test, mélangés par train_test_split, reproductibles grâce à seed.
Renvoie (train, test), deux tableaux d'indices."""
    train, test = train_test_split(np.arange(n), train_size=ratio, random_state=seed)
    return train, test

def rmse_par_groupe(y, pred, groupes):
    """RMSE pour chaque valeur de groupes (par exemple la région), avec un masque par groupe.
Renvoie un dict groupe -> RMSE."""
    raise NotImplementedError('J6 : à compléter')

def meilleure_variable(creatures, colonnes=COLONNES_ORACLE, seed=0):
    """Une droite par variable seule (regression_simple sur le train), R² sur le test.
Renvoie un dict variable -> R² test, de la meilleure à la moins bonne."""
    raise NotImplementedError('J6 : à compléter')

def matrice(creatures, colonnes=COLONNES_ORACLE):
    """Tableau n × p attendu par scikit-learn : une ligne par créature, une colonne
par variable (np.column_stack)."""
    raise NotImplementedError('J6 : à compléter')

def entrainer_oracle(creatures, colonnes=COLONNES_ORACLE, seed=0):
    """LinearRegression sur les créatures dont la puissance est connue : fit sur le
train, predict sur le test. Renvoie un dict avec le modèle, les colonnes utilisées
R² train et test, RMSE test et RMSE par région."""
    raise NotImplementedError('J6 : à compléter')

def oracle_descente(creatures, colonnes=COLONNES_ORACLE, seed=0, eta=0.001, tours=50):
    """Bonus J6 : les mêmes coefficients, par descente de gradient (SGDRegressor sur les
colonnes normalisées par StandardScaler, comme en cours), tour par tour.
Renvoie un dict : coefficients et intercept ramenés à l'échelle d'origine, la MSE de
chaque tour sur le train (pertes) et la RMSE sur le test."""
    raise NotImplementedError('J6 : à compléter')

def completer_puissance(creatures, resultat):
    """Prédit la puissance des créatures où elle manque, avec le modèle de
entrainer_oracle (predict). Renvoie le nombre de créatures complétées."""
    raise NotImplementedError('J6 : à compléter')
