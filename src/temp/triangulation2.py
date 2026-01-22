import math
import time
import numpy as np

from .mouvements import *
from .camera_class import *



robot = Deplacements()
cam = Camera()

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

    return x, y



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

    sol1 = (x0 + h * (-dy) / D, y0 + h * (dx) / D)
    sol2 = (x0 - h * (-dy) / D, y0 - h * (dx) / D)

    def inside_circle(p):
        return p[0]**2 + p[1]**2 <= R**2 + 1e-6

    if inside_circle(sol1) and not inside_circle(sol2):
        return sol1
    if inside_circle(sol2) and not inside_circle(sol1):
        return sol2
    if inside_circle(sol1) and inside_circle(sol2):
        return sol1  # choix arbitraire à changer si besoin
    return None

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

async def triangulation_camera(cam,robot):

    detected = [False] * 4
    distances = [None] * 4

    print("Début du tour 360°")

    for step in range(15):
        await robot.tourne(25)
        time.sleep(6)

        try:
            ids, angle1, angle2, dists = cam.detecte()


            if ids is None or len(ids) == 0:
                continue

            ids_flat = np.array(ids).flatten()
            dists_flat = np.array(dists).flatten()

            for k in range(len(ids)):
                id = int(ids_flat[k])
                dist = float(dists_flat[k])
                print(f"Analyse ID: {id} (Dist: {dist:.2f})")
                if 1 <= id <= 4:
                    detected[id - 1] = True
                    distances[id - 1] = dists_flat[k]


        except Exception as e:
            print("problème de caméra !: ", e)

    print("Balises détectées :", detected)
    print("Distances :", distances)

    ids_ok = [i + 1 for i in range(4) if detected[i]]
    print("ids_ok :")
    print(str(ids_ok))
    d_ok = {i + 1: distances[i] for i in range(4) if detected[i]}

    n = len(ids_ok)

    if n >= 3:
        print("coucou1")
        pos = triangulation_3_balises(ids_ok, d_ok)
        if pos is not None:
            print("coucou2")
            print("Position estimée (3 balises) :", pos ,"angle robot :", angle_pos_robot(pos),"secteur1 :", secteur1(pos),"secteur2 :", secteur2(pos))
            return pos

   
    if n == 2:
        print("coucou3")
        id1, id2 = ids_ok
        pos = triangulation_2_balises(id1, d_ok[id1], id2, d_ok[id2])
        if pos is not None:
            print("coucou4")
            print("Position estimée (2 balises) :", pos ,"angle robot :", angle_pos_robot(pos),"secteur1 :", secteur1(pos),"secteur2 :", secteur2(pos))
            return pos

    print("Impossible de trianguler avec les balises détectées.")
    return None



#if __name__ == "__main__":

    #position = triangulation_camera()
    #print("Position finale :", position)