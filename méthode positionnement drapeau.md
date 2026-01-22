Méthode repérage drapeau

Lors de la triangulisation, le véhicule peut détecter des drapeaux. À l'issue de la triangulisation, le robot connaît (xm, ym)=(rm, θm) sa position avec une précision Δp à déterminer expérimentalement

Les drapeux ne peuvent se situer qu'en (R1=20cm ou R2=150cm, (2k+1)π/8 | k ∈ [0, 7] )


### Le robot mémorise la distance Dd au drapeau

On résout l'équation du cercle  : (x-xm)² + (y-ym)² = Dd²
On développe : x² + xm² - 2xxm + y² + ym² - 2yym = Dd²
On remarque que : x² + y² = R1² ou R2², que l'on note simplement Ri², car les drapeaux se situent sur les cercles
L'équation devient : xxm + yym = 1/2 * [Ri² + (xm² + ym²) - Dd²] = Cste = C
La solution est donc une droite qui admet au plus 2 intersections avec les 2 cercles

Même y² = sqrt(Ri² - x²), donc l'équation est simplement de la forme : 
    Ax² + sqrt(Ri² - x²) = B 

On a donc au total au plus 4 solutions à cette étape


### Comparaison

Les solutions données par le calcul mathématique sont à comparer avec les positions possibles de drapeaux
Au plus 4 solutions peuvent rester


### Détermination finale de la position

On déplace le robot aléatoirement
On effectue le même procédé, sauf qu'ici Dd = Dd', xm = xm' et ym = ym' : On obtient 4 nouvelles solutions

On cherche des solutions du système : 

      xxm + yym = C
      xxm' + yym' = C'

Le déterminant du système vaut : Δ = xmym' - xm'ym
  Δ = 0 ssi le parrallélograme de côté (xm, ym) et (xm', ym') est d'aire nulle ssi (xm, ym) et (xm', ym') sont colinéaires

En déplaçant aléatoirement le robot, il y a peu de chance de se déplacer colinéairement au drapeau, en quelques essaies au grand maximum, on obtient la position finale du drapeau.