#triangulation

import numpy as np
import cv2
import cv2.aruco as aruco

import time
from motors.deplacements import *
from Camera.camera_class import *


robot=Deplacements()
cam=Camera()


def triangulation_camera():
    l=[False, False, False, False]
    d=[None,None,None,None]
    for step in range(12):
        robot.tourne(30)
        time.sleep(2)

        ids, angle1, angle2, distances = cam.detecte()

        if len(ids) == 0:
            continue

        else :
            for id in ids:
                if id <= 4 and id>0:
                    l[id-1]=True
                    idex = ids.index(id)
                    d[id-1]=distances[idex]
        
    print (l,d)
    n=0
    for i in range (4):
        if l[i]==1:
            n+=1
    
    if n==3:
        if l[0] and l[1] and l[2]:

            A=d[0]**2-d[1]**2-22500
            B=d[1]**2-d[2]**2+22500
            x=(B-A)/600
            y=(A+B)/600
            print ("position triang =",x,",",y)


    return False


    ids, angle1, angle2, distances = cam.detecte()




def get_marq():
    RET, frame = cam.read()
    if frame is None : return 
    (corners, ids, rejected) = cv2.aruco.detectMarkers(frame, cam.arucoDict, parameters=cam.arucoParams)

if __name__ == '__main__':
    triangulation_camera()