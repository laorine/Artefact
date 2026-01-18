from API.API import *
from  motors.controller import *
import math


R1 = 20     # rayon intérieur (cm)
R2 = 150    # rayon extérieur (cm)
dmin = 1    # distance max pour dire on y est
PAS = 10    # distance à laquelle on avance (cm)
theta = 5   #angle de tourne (°)


"""
Pour le code, on avance par petits pas et on vérifie à chaque fois angle etc
"""

demarrer_course()


"""def oriente_drapeau(num):
    ID = view.get_id_list()
    while num not in ID:
        tourne(theta)
        ID = view.get_id_list()


def initialisation_direction():
    xm, ym = triangulisation()
    theta = math.atan2(ym, xm) 

    if 0 <= theta < math.pi :
        oriente_drapeau(2)
    else:
        oriente_drapeau(4)"""


def norme(x, y):
    return math.sqrt(x**2 + y**2)


def angle_vers(x1, y1, x2, y2):
    """Angle à viser depuis (x1,y1) vers (x2,y2)"""
    return math.atan2(y2 - y1, x2 - x1)     #ici atan2 parce qu'on est pas bijectif avec un simple arctan(y/x)


def deplacer_vers(xm, ym, x, y):
    """
    Déplace le robot de (xm, ym) vers (x, y)
    """

    xcur, ycur = xm, ym

    while norme(xcur - x, ycur - y) > dmin:

        angle = angle_vers(xcur, ycur, x, y)
        
        tourne(angle)      
        avance(PAS)       
        
        xcur, ycur = triangulisation()