import math
import time
import numpy as np

from mouvements import *
from camera_class import *

R = 150.0  # rayon du cercle


BALISES = {
    1: (0.0,  R),    # pi/2
    2: ( R, 0.0),    # 0
    3: (0.0, -R),    # 3pi/2
    4: (-R, 0.0)     # pi
}



def triangulation_3_balises(ids, d):
    i1, i2, i3 = ids[:3]

    x1, y1 = BALISES[i1]
    x2, y2 = BALISES[i2]
    x3, y3 = BALISES[i3]

    d1, d2, d3 = d[i1], d[i2], d[i3]

    A = 2 * (x2 - x1)
    B = 2 * (y2 - y1)
    C = d1**2 - d2**2 + x2**2 - x1**2 + y2**2 - y1**2

    D = 2 * (x3 - x1)
    E = 2 * (y3 - y1)
    F = d1**2 - d3**2 + x3**2 - x1**2 + y3**2 - y1**2

    det = A * E - B * D
    if abs(det) < 1e-6:
        return None

    x = (C * E - B * F) / det
    y = (A * F - C * D) / det

    return [x, y]



def triangulation_2_balises(id1, d1, id2, d2):
    x1, y1 = BALISES[id1]
    x2, y2 = BALISES[id2]

    dx = x2 - x1
    dy = y2 - y1
    D = math.hypot(dx, dy)

    if D == 0:
        return None

    a = (d1**2 - d2**2 + D**2) / (2 * D)
    h2 = d1**2 - a**2
    if h2 < 0:
        return None

    h = math.sqrt(h2)

    x0 = x1 + a * dx / D
    y0 = y1 + a * dy / D

    sol1 = [x0 + h * (-dy) / D, y0 + h * (dx) / D]
    sol2 = [x0 - h * (-dy) / D, y0 - h * (dx) / D]

    def inside_circle(p):
        return p[0]**2 + p[1]**2 <= R**2 + 1e-6

    if inside_circle(sol1) and not inside_circle(sol2):
        return sol1
    if inside_circle(sol2) and not inside_circle(sol1):
        return sol2
    if inside_circle(sol1) and inside_circle(sol2):
        return sol1  # choix arbitraire à changer si besoin
    return None

def cote_balise(pos_balise, pos_robot):
    bx, by = pos_balise
    rx, ry = pos_robot

    nx, ny = -bx, -by  #vecteur normale à la balise vers centre

    # vecteur balise vers position robot
    vx, vy = rx - bx, ry - by

    cross = nx * vy - ny * vx #produit vect

    return cross  # >0 : à gauche, <0 : à droite  !!!


def minimum(xtheo,ytheo, positions_possibles): #position trouvee, positions avec positons_possibles_drapeau
    new_liste = []
    x1=positions_possibles[0][0]
    y1=positions_possibles[0][1]
    x2=positions_possibles[1][0]
    y2=positions_possibles[1][1]
    Delta1 = (xtheo - x1)**2 + (ytheo- y1)**2
    Delta2 = (xtheo - x2)**2 + (ytheo- y2)**2
    if Delta1<Delta2 :
        return positions_possibles[0]
    else :
        return positions_possibles[1]


def triangulation_2_balises_bis(id1, d1, id2, d2, id_ref, angle2, infos, robot):   #attention ! on prend id ref arbitrairement quand on appele la fonction entre les deux détectées (à voir si on a bien angle 2)

    xtheo, ytheo, _ = robot.get_position()
    
    x1, y1 = BALISES[id1]
    x2, y2 = BALISES[id2]

    dx = x2 - x1
    dy = y2 - y1
    D = math.hypot(dx, dy)

    if D == 0:
        return None

    a = (d1**2 - d2**2 + D**2) / (2 * D)
    h2 = d1**2 - a**2
    if h2 < 0:
        return None

    h = math.sqrt(h2)

    x0 = x1 + a * dx / D
    y0 = y1 + a * dy / D

    sol1 = [x0 + h * (-dy) / D, y0 + h * (dx) / D]
    sol2 = [x0 - h * (-dy) / D, y0 - h * (dx) / D]
    positions_possibles = [sol1,sol2]
    return minimum(xtheo,ytheo, positions_possibles)
    """if d1>d2 :
        id_proche = id2
    else :
        id_proche = id1
    
    prod1 = sol1[0]*sol1[1]
    prod2 = sol2[0]*sol2[1]
    o=infos[id_proche-1][3]
    if id_proche == 1 or id_proche == 3:
        if o=="G" :
            print("Gauche")
            if prod1>0 :
                print("prod1 > 0")
                return sol1
            else :
                print("prod1 < 0")
                return sol2
        
        else :
            print("Droit")
            if prod1<0 :
                print("prod1 < 0")
                return sol1
            else :
                print("prod1 > 0")
                return sol2
    else :
        print(id_proche)
        if o=="D" :
            print("Droit")
            if prod1>0 :
                print("prod1 > 0")
                return sol1
            else :
                print("prod1 < 0")
                return sol2
        
        else :
            print("Gauche")
            if prod1<0 :
                print("prod1 < 0")
                return sol1
            else :
                print("prod1 >0")
                return sol2"""



"""
    balise_pos = BALISES[id_ref]

    s1 = cote_balise(balise_pos, sol1)
    print("S1 :" + str(s1))
    print("A2 :" + str(angle2))
    print("ID1 : " + str(id_ref))
    s2 = cote_balise(balise_pos, sol2)

    # choix selon signe angle2
    if angle2 < 0:
        return sol1 if s1 > 0 else sol2
    else:
        return sol1 if s1 < 0 else sol2"""


def secteur1(pos):
    s="-"
    x=pos[0]
    y=pos[1]
    if pos[0]==0 and pos[1]==0:
        s="O"

    elif x>0 and y>0 and x<=y :
        s="A"
    elif x>0 and y>0 and x>=y :
        s="B"
    
    elif x>0 and y<0 and x>=-y :
        s="C"
    elif x>0 and y<0 and x<=-y :
        s="D"
    
    elif x<0 and y<0 and x>=y :
        s="E"
    elif x<0 and y<0 and x<=y :
        s="F"
    
    elif x<0 and y>0 and -x>=y :
        s="G"
    elif x<0 and y>0 and -x<=y :
        s="H"
    
    return s
    
def angle_pos_robot(pos):
    x=pos[0]
    y=pos[1]
    theta = math.atan2(x, y)
    a=1.570796-theta
    return math.ceil(a*57.29577951)

def secteur2(pos):
    x=pos[0]
    y=pos[1]
    theta = math.atan2(y, x)  # [-pi, pi]
    
    if theta < 0:
        theta += 2 * math.pi  # [0, 2pi]

    if 0 <= theta < math.pi/4:
        return "A"
    elif math.pi/4 <= theta < math.pi/2:
        return "B"
    elif math.pi/2 <= theta < 3*math.pi/4:
        return "C"
    elif 3*math.pi/4 <= theta < math.pi:
        return "D"
    elif math.pi <= theta < 5*math.pi/4:
        return "E"
    elif 5*math.pi/4 <= theta < 3*math.pi/2:
        return "F"
    elif 3*math.pi/2 <= theta < 7*math.pi/4:
        return "G"
    else:
        return "H"

#angle oriente
def trouver_angle_robot(ma_pos, id_balise, a1): # pos robot, id_balise, angle1
    pos_balise = BALISES[id_balise]

    delta_y1 = ma_pos[1]-pos_balise[1]
    delta_x1 =  ma_pos[0] - pos_balise[0]  # a verifier
    delta_y2 = pos_balise[1]-ma_pos[1]
    delta_x2 =  pos_balise[0]-ma_pos[0]

    theta_tan_1 = -a1 + math.degrees(math.atan2(delta_y1,delta_x1)) # a verifier
    theta_tan_2 = -a1 + math.degrees(math.atan2(delta_y2,delta_x2))

    return [theta_tan_1%360,theta_tan_2%360]

def triangulation_camera(cam,robot):

    detected = [False] * 4
    infos = [None] * 4 #distances, angle1, angle2, orientation
    compteur_balise = []

    print("Début du tour 360°")

    for step in range(18):
        robot.tourne(20)
        time.sleep(1.8)

        ids, angle1, angle2, dists, orient = cam.detecte()

        if ids is None or len(ids) == 0:
            continue

        ids_flat = np.array(ids).flatten()
        dists_flat = np.array(dists).flatten()
        angle1_flat = np.array(angle1).flatten()
        angle2_flat = np.array(angle2).flatten()


        for k in range(len(ids_flat)):
            id = int(ids_flat[k])
            dist = float(dists_flat[k])
            angl1 = float(angle1_flat[k])
            angl2 = float(angle2_flat[k])
            orientation = orient

            print(f"Analyse ID: {id} (Dist: {dist:.2f})")
            if 1 <= id <= 4 and not detected[id - 1]:
                compteur_balise.append(id)
                detected[id - 1] = True
                infos[id - 1] = [dist, angl1, angl2, orientation]

        if len(compteur_balise) >=3 :
            break

    print("Balises détectées :", detected)

    ids_ok = [i + 1 for i in range(4) if detected[i]]
    print("ids_ok :")
    print(str(ids_ok))
    d_ok = {i + 1: infos[i][0] for i in range(4) if detected[i]}

    n = len(ids_ok)

    if n >= 3:
        pos = triangulation_3_balises(ids_ok, d_ok)
        if pos is not None:
            print("Position estimée (3 balises) :", pos ,"angle robot :", angle_pos_robot(pos),"secteur1 :", secteur1(pos),"secteur2 :", secteur2(pos))
            id_dernier_balise = compteur_balise[-1]
            theta = trouver_angle_robot(pos,id_dernier_balise , infos[id_dernier_balise -1][1])
            return pos+theta
  
    if n == 2:
        id1, id2 = ids_ok
        if (id1==1 and id2==3) or (id1==2 and id2==4) or (id1==3 and id2==1) or (id1==4 and id2==2) :
            a2 = infos[id1-1][2]
            print("2bis")
            pos = triangulation_2_balises_bis(id1, d_ok[id1], id2, d_ok[id2], id1, a2, infos, robot)
        else :
            print("2")
            pos = triangulation_2_balises(id1, d_ok[id1], id2, d_ok[id2])
        #se mettre en face  d'une balise
        id_balise_face = None
        while id_balise_face == None :
            robot.tourne(20)
            time.sleep(1.8)

            ids, angle1, angle2, dists, _ = cam.detecte()

            if ids is None or len(ids) == 0:
                continue

            ids_flat = np.array(ids).flatten()
            dists_flat = np.array(dists).flatten()
            angle1_flat = np.array(angle1).flatten()
            angle2_flat = np.array(angle2).flatten()

            for k in range(len(ids_flat)):
                id = int(ids_flat[k])
                if 1 <= id <= 4:
                    dist = float(dists_flat[k])
                    angl1 = float(angle1_flat[k])
                    angl2 = float(angle2_flat[k])
                    print(f"Analyse ID: {id} (Dist: {dist:.2f})")
                    infos[id - 1] = [dist, angl1, angl2]
                    id_balise_face = id

        if pos is not None:
            print("Position estimée (2 balises) :", pos ,"angle robot :", angle_pos_robot(pos),"secteur1 :", secteur1(pos),"secteur2 :", secteur2(pos))
            theta = trouver_angle_robot(pos, id_balise_face , infos[id_balise_face -1][1])
            return pos + theta

    print("Impossible de trianguler avec les balises détectées.")
    return None


"""
if __name__ == "__main__":
    robot = Deplacements()
    cam = Camera()
    position = triangulation_camera(cam, robot)
    print("Position finale :", position)"""