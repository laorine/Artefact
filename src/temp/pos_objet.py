import math
import time
import numpy as np

from .mouvements import *
from .camera_class import *
from .triangulation2 import *

def calcul_pos_drapeau(pos_robot, d, a1):
     x_robot = pos_robot[0]
     y_robot = pos_robot[1]
     theta = pos_robot[2]

     x= math.cos(math.radians(theta-a1))*d + x_robot
     y = math.sin(math.radians(theta-a1))*d + y_robot
     return [x,y]

R1 = 20
R2 = 150

def positons_possibles_drapeau():
    positions = []
    for rayon in (R1, R2):
        for k in range(8):
            theta = (2*k + 1) * math.pi/8
            x = rayon*math.cos(theta)
            y = rayon*math.sin(theta)
            positions.append([x,y])
    return positions

def minimum(liste_drapeau, positions_possibles): #position trouvee, positions avec positons_possibles_drapeau
    new_liste = []
    for drapeau in liste_drapeau:
        if drapeau is not None :
            x0, x = drapeau[0], positions_possibles[0][0]
            y0, y = drapeau[1], positions_possibles[0][1]
            dx0 = (x - x0)**2
            dy0 = (y-y0)**2
            Delta_x = dx0 + dy0
            id_final = 0
            for elt in range(1, len(positions_possibles)) :
                dx1 = (x0 - positions_possibles[elt][0])**2
                dy1 = (y0 - positions_possibles[elt][1])**2
                new_delta = dx1 + dy1
                if new_delta - Delta_x < 0:
                    id_final = elt
                    Delta_x = new_delta
            new_liste.append(positions_possibles[id_final])
        else :
            new_liste.append(None)
    return new_liste


async def recherche_drapeau(cam, robot) :
        #i = id-5
        liste_drapeau = [None] * 10 # x, y par drapeau
        info_cam = [None] * 10 # distances et angle2 par drapeau

        #### triangulation
        detected_balise = [False] * 4
        infos_balise = [None] * 4 #distances, angle1, angle 2
        compteur_balise = []
        pos=None
        ###


        print("Début du tour 360°")

        for step in range(18):
            await robot.tourne(20)
            await asyncio.sleep(1)
            try :
                ids, angle1, angle2, dists = cam.detecte()

                if ids is None or len(ids) == 0:
                    continue
                
                ids_flat = np.array(ids).flatten()
                dists_flat = np.array(dists).flatten()
                angle1_flat = np.array(angle1).flatten()
                angle2_flat = np.array(angle2).flatten()

                for k in range(len(ids_flat)):
                    id = int(ids_flat[k])
                    dist = float(dists_flat[k])
                    ang1 = float(angle1_flat[k])
                    ang2 = float(angle2_flat[k])
                    print(f"Analyse ID: {id} (Dist: {dist:.2f})")
                    if 5 <= id <= 14 and info_cam[id-5] is None:
                        info_cam[id-5] = [dist, ang1]
                        (x,y) = calcul_pos_drapeau(robot.get_position(), dist, ang1)
                        liste_drapeau[id-5]=[x,y]

                ### balise
                    if 1 <= id <= 4 and not detected_balise[id - 1]:
                        compteur_balise.append(id)
                        detected_balise[id - 1] = True
                        infos_balise[id - 1] = [dist, ang1, ang2]

            except Exception as e:
                print("problème de caméra !: ", e)

        ids_ok = [i + 1 for i in range(4) if detected_balise[i]]
        print("ids_ok :")
        print(str(ids_ok))
        d_ok = {i + 1: infos_balise[i][0] for i in range(4) if detected_balise[i]}

        n = len(ids_ok)

        if n >= 3:
            pos = triangulation_3_balises(ids_ok, d_ok)

        if n == 2:
            id1, id2 = ids_ok
            a2 = infos_balise[id1-1][2]
            pos = triangulation_2_balises_bis(id1, d_ok[id1], id2, d_ok[id2], id1, a2, infos_balise, robot)  # attention : est-ce qu'on fait un test pour savoir si on a des balises face à face (et utiliser la fonction bis que dan sce cas) ou est ce qu'on utilise toujours la bis ? à tester
            

        if pos is not None :
            #se mettre en face  d'une balise
            id_balise_face = None
            counter = 0
            while id_balise_face == None and counter < 18:
                counter +=1
                await robot.tourne(20)
                await asyncio.sleep(1)

                ids, angle1, angle2, dists = cam.detecte()

                if ids is None or len(ids) == 0:
                    continue

                ids_flat = np.array(ids).flatten()
                dists_flat = np.array(dists).flatten()
                angle_flat = np.array(angle1).flatten()

                for k in range(len(ids_flat)):
                    id = int(ids_flat[k])
                    if 1 <= id <= 4:
                        dist = float(dists_flat[k])
                        angl = float(angle_flat[k])
                        print(f"Analyse ID: {id} (Dist: {dist:.2f})")
                        infos_balise[id - 1] = [dist, angl]
                        id_balise_face = id
            if counter >= 18 and id_balise_face == None:
                pos = None
                await robot.log(f"robot 3 pas reussi a trianguler")
            else :
                theta = trouver_angle_robot(pos, id_balise_face , infos_balise[id_balise_face -1][1])
                print("Position estimée pdt search flag :", pos ,"angle robot :", theta,"secteur2 :", secteur2(pos))

                pos =  pos + [theta]

        print(liste_drapeau)
        new_liste = minimum(liste_drapeau, positons_possibles_drapeau()) # on prend la position de drapeau la plus probable
        return new_liste, pos # liste sous la forne [[x,y], [x,y]] ou i = id-5
