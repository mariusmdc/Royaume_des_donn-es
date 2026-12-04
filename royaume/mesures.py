"""Outils de mesure (S1) : temps et pic mémoire d'un appel."""
import time
import tracemalloc


def mesurer(f, *args, **kwargs):
    """Exécute f(*args, **kwargs) et renvoie (resultat, secondes, pic_mo).

    Le temps est mesuré sans tracemalloc (qui ralentit le programme),
    puis la mémoire lors d'un second appel.
    """
    debut = time.perf_counter()
    resultat = f(*args, **kwargs)
    secondes = time.perf_counter() - debut
    tracemalloc.start()
    f(*args, **kwargs)
    _, pic = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return resultat, secondes, pic / 1e6
