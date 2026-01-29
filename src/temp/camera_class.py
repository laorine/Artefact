import numpy as np
import cv2
import cv2.aruco as aruco

import threading
import queue


# Gestion de la caméra


CAMERA_NUM = 0
MARKER_SIZE_MIN = 2
MARKER_SIZE_MAX = 10
FOCAL = 1237
CX0=370  #abscisse au centre de la caméra (potentielement à déterminer plus précisément)




class Camera:

    #ouverture de camera - si name=0, on utilise la caméra par défaut 
    def __init__(self,name = CAMERA_NUM):
        self.active = False
        self.last_frame = []
        self.camera = cv2.VideoCapture(name)
        self.width = self.camera.get(cv2.CAP_PROP_FRAME_WIDTH)   #normalement width/2 ~ CX0
        self.height = self.camera.get(cv2.CAP_PROP_FRAME_HEIGHT)
        self.fps = self.camera.get(cv2.CAP_PROP_FPS)

        self.dist = 0
        #print('Camera ' + str(name) + ' opened ' + str(self.width)+'x'+str(self.height)+'@'+str(self.fps) )
        self.angle1=0
        self.angle2=0
        self.orientation_pot=None
        self.arucoDict = cv2.aruco.Dictionary_get(cv2.aruco.DICT_6X6_50)
        self.arucoParams = cv2.aruco.DetectorParameters_create()
         
       

        self.camMatrix=np.array([[FOCAL,0,self.width/2],[0,FOCAL,self.height/2],[0,0,1]])
        self.distCoeffs=np.zeros(5)



        
    def stop(self):
        self.camera.release()
        cv2.destroyAllWindows()


    #affichage de l'image -  uniquement pour vos tests sous bureau linux/win/osx ...
    def show_frame(self):
        if len(self.last_frame)>0:
            cv2.imshow("Live", self.last_frame)
            self.last_frame = []

    def grab(self):


        DIST = []
        ANGLE1 = []
        ANGLE2 = []
        # lire plusieurs fois pour vider le buffer
        for _ in range(5):  
            RET, frame = self.camera.read()
            if frame is None : return 
            #detection des marqueurs pour une image
            (corners, ids, rejected) = cv2.aruco.detectMarkers(frame, self.arucoDict, parameters=self.arucoParams)
        #	for i, corner in enumerate(corners):
        #       c = corner[0]
        #       cx = int((c[0][0] + c[2][0]) / 2.0)
        #       cy = int((c[0][1] + c[2][1]) / 2.0)
                #cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)
                #cv2.putText(frame, f"ID {ids[i][0]}", (cx + 10, cy),
                #           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
        #print(ids)

        if ids is not None:
            mss=np.zeros(len(ids))
            for i in range (0,len(ids)):
                if ids[i][0] in [1,2,3,4]:
                    mss[i] = MARKER_SIZE_MAX
                else:
                    mss[i] = MARKER_SIZE_MIN

                rvecs,tvecs,_ = cv2.aruco.estimatePoseSingleMarkers(corners, mss[i],self.camMatrix,self.distCoeffs)
                for rvec, tvec in zip(rvecs,tvecs):
                    rvec=rvec.reshape(3)
                    tvec=tvec.reshape(3)


                    R,_=cv2.Rodrigues(rvec)
                    cam_pos=-R.T @ tvec
                    self.dist = float(np.linalg.norm(tvec))
                    DIST=self.dist
                    print("distance =",self.dist)
                    #print("X=",cam_pos[0])
                    #print("Y (sans doute hauteur)=",cam_pos[1])
                    #print("Z=",cam_pos[2])
                    v = cam_pos
                    norm_v = np.linalg.norm(v)

                    #if norm_v > 0:
                     #   cos_angle = v[2] / norm_v
                     #   cos_angle = np.clip(cos_angle, -1, 1)
                     #   angle_rad = np.arccos(cos_angle)
                     #   self.angle2 = float(np.degrees(angle_rad))  
                    

                    if norm_v > 1e-6:
                        vx, vy, vz = v / norm_v
                        # angle signé entre la normale (Z balise) et la caméra
                        # signe = gauche / droite
                        angle_rad = np.arctan2(vx, vz)
                        self.angle2 = np.degrees(angle_rad)
                    else:
                        self.angle2 = 0.0


                    ANGLE2=self.angle2
                    print("angle compliqué =", self.angle2)
                    """
                    R,_ = cv2.Rodrigues(rvec)
                    marker_normal = R[:,2]     # vecteur normal du marqueur dans le repère caméra
                    v = tvec                   # vecteur caméra -> marqueur
                    v_norm = np.linalg.norm(v)
                    if v_norm > 0:
                        cosang = (marker_normal @ (v / v_norm))
                        cosang = np.clip(cosang, -1.0, 1.0)
                        self.angle2 = np.degrees(np.arccos(cosang))
                    else:
                        self.angle2 = 0
                    print("angle compliqué =", self.angle2)
"""
                    #possibilité de calculer angle facile ici

                
        for k in range (0,len(corners)):
            c = corners[k][0]
            cx = int((c[0][0] + c[2][0]) / 2.0)
            cy = int((c[0][1] + c[2][1]) / 2.0)
            p = np.linalg.norm(c[1] - c[2])
            #self.dist = (mss[k]*FOCAL)/p
            #print(self.dist)

            #permet de trouver l'abscisse au centre
            print("cx=",cx)  
            #print(cy)

            a=cx-CX0
            b=np.arcsin(a/FOCAL)
            ANGLE1=self.angle1
            self.angle1 = np.degrees(b)

            print("angle facile =",self.angle1)

        for k in range (0,len(corners)):
            c = corners[k][0]
            #dgauche = (c[0][0]-c[3][0])**2 + (c[0][1]-c[3][1])**2
            #ddroite = (c[1][0]-c[2][0])**2 + (c[1][1]-c[2][1])**2
            dgauche = (c[0][1]-c[3][1])
            ddroite = (c[1][1]-c[2][1])
            print("dgauche : ")
            print(dgauche)
            print("ddroite : ")
            print(ddroite)
            if dgauche<ddroite:
                self.orientation_pot = "G"
            else :
                self.orientation_pot = "D"

                
        if not RET:
            self.last_frame = []
            return False

        self.last_frame = frame
        return True


    def frame(self):
        RET, frame = self.camera.read()
        return frame

    def detecte(self):

        dist_list = []
        angle1_list = []
        angle2_list = []
        orientation_list =[]
        # lire plusieurs fois pour vider le buffer
        for _ in range(5):  
            RET, frame = self.camera.read()
            if frame is None : raise Exception # A voir pour l'exception


            #detection des marqueurs pour une image
            (corners, ids, rejected) = cv2.aruco.detectMarkers(frame, self.arucoDict, parameters=self.arucoParams)
        
        if ids is not None:
            mss=np.zeros(len(ids))
            for i in range (0,len(ids)):
                if ids[i][0] in [1,2,3,4]:
                    mss[i] = MARKER_SIZE_MAX
                else:
                    mss[i] = MARKER_SIZE_MIN

                rvecs,tvecs,_ = cv2.aruco.estimatePoseSingleMarkers(corners, mss[i],self.camMatrix,self.distCoeffs)
                for rvec, tvec in zip(rvecs,tvecs):
                    rvec=rvec.reshape(3)
                    tvec=tvec.reshape(3)


                    R,_=cv2.Rodrigues(rvec)
                    cam_pos=-R.T @ tvec
                    self.dist = float(np.linalg.norm(tvec))
                    dist_list.append(self.dist)
                    print("distance =",self.dist)
                    
                    v = cam_pos
                    norm_v = np.linalg.norm(v)

                    if norm_v > 0:
                        cos_angle = v[2] / norm_v
                        cos_angle = np.clip(cos_angle, -1, 1)
                        angle_rad = np.arccos(cos_angle)
                        self.angle2 = float(np.degrees(angle_rad))
                    else:
                        self.angle2 = 0.0
                    angle2_list.append(self.angle2)
                    print("angle compliqué =", self.angle2)

                
        for k in range (0,len(corners)):
            c = corners[k][0]
            cx = int((c[0][0] + c[2][0]) / 2.0)
            cy = int((c[0][1] + c[2][1]) / 2.0)
            p = np.linalg.norm(c[1] - c[2])

            a=cx-CX0
            b=np.arcsin(a/FOCAL)
            self.angle1 = np.degrees(b)
            angle1_list.append(self.angle1)

            print("angle facile =",self.angle1)
                
        for k in range (0,len(corners)):
            c = corners[k][0]
            dgauche = (c[0][0]-c[3][0])**2 + (c[0][1]-c[3][1])**2
            ddroite = (c[1][0]-c[2][0])**2 + (c[1][1]-c[2][1])**2
            print("dgauche : ")
            print(dgauche)
            print("ddroite : ")
            print(ddroite)
            if dgauche<ddroite:
                self.orientation_pot = "G"
            else :
                self.orientation_pot = "D"
            orientation_list.append(self.orientation_pot)

        self.last_frame = frame
        if ids is None : 
            ids = [] 
        else: 
            ids = ids[0]
        return (ids,angle1_list,angle2_list,dist_list,orientation_list)


    def start(self):
        self.active = True
        while self.active:
            #ok = self.grab()
            #if not ok:
            #    print('No frame, aborting')
            #    break

            #print(self.frame())
            #print(self.detecte())

            #self.show_frame()  (la cam ne marche pas )

            KEY = cv2.waitKey(1)  # wait for key press (ne marche plus si la cam est activé )
            if KEY == ord("q"):
                self.active = False  



#test 
"""
if __name__ == '__main__':
    camera = Camera()
    camera.start()
    camera.detecte()
    camera.stop()"""