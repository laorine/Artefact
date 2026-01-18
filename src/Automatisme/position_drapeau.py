import math

R1 = 20
R2 = 150

"""
On établit la liste des positions que peuvent prendre les drapeaux sur le cercle
"""

def positions_possibles_drapeaux():
    positions = []
    for R in (R1, R2):
        for k in range(8):
            theta = (2*k + 1) * math.pi / 8
            x = R * math.cos(theta)
            y = R * math.sin(theta)
            positions.append((x, y))
    return positions


"""
Retourne au maximum 4 positions qui peuvent convenir pour les drapeaux
"""

def solutions_depuis_mesure(xm, ym, Dd, Δp = 0):

    solutions_possibles = []

    for (x, y) in positions_possibles_drapeaux():
        Ri2 = x**2 + y**2                               #vaut R1 ou R2
        C = 0.5 * (Ri2 + xm**2 + ym**2 - Dd**2)

        if abs(x*xm + y*ym - C) < Δp:
            solutions_possibles.append((x, y))

    return solutions_possibles


"""
Retourne normalement une position qui convient
"""
def position_finale(xm, ym, Dd, xm2, ym2, Dd2,  Δp = 0):
    
    sol1 = solutions_depuis_mesure(xm, ym, Dd, Δp)
    sol2 = solutions_depuis_mesure(xm2, ym2, Dd2, Δp)

    solutions_finales = [
        pos for pos in sol1
        if any(math.dist(pos, q) < Δp for q in sol2)  #dist permet de calculer la distance euclidienne
    ]

    return solutions_finales