"""S2 · Recherche dichotomique, écrite à la main (sans le module bisect).
"""
def premiere_position(t, x):
    """Comme bisect_left : premier indice i tel que t[i] >= x."""
    bas, haut = 0, len(t);
    while bas < haut:
        milieu = (bas + haut) // 2
        if t[milieu] < x :
            bas = milieu + 1
        else:
            haut = milieu
    return bas

def position_apres(t, x):
    """Comme bisect_right : premier indice i tel que t[i] > x."""
    bas, haut = 0, len(t)
    while bas < haut:
        milieu = (bas + haut) // 2
        if t[milieu] <= x:
            bas = milieu + 1
        else:
            haut = milieu
    return bas

def compter(t, a, b):
    """Nombre de valeurs de la liste triée t dans [a, b]."""
    if a > b:
        return 0
    return position_apres(t, b) - premiere_position(t, a)

