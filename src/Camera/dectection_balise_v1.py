import cv2
import cv2.aruco as aruco
import numpy as np



# ------------------------------
# Initialisation caméra
# ------------------------------
def camera_open(name=1):
    camera = cv2.VideoCapture(name)
    width = camera.get(cv2.CAP_PROP_FRAME_WIDTH)
    height = camera.get(cv2.CAP_PROP_FRAME_HEIGHT)
    fps = camera.get(cv2.CAP_PROP_FPS)
    print(f"Camera {name} ouverte ({width}x{height}@{fps}fps)")
    return camera

def camera_close(camera):
    camera.release()
    print("Camera fermée.")

# ------------------------------
# Détection ArUco (nouvelle API)
# ------------------------------
arucoDict = aruco.getPredefinedDictionary(aruco.DICT_6X6_250) #balise en 6 x 6 attention !!
arucoParams = aruco.DetectorParameters()
detector = aruco.ArucoDetector(arucoDict, arucoParams)

# ------------------------------
# Boucle principale
# ------------------------------
camera = camera_open()

while True:
    ret, frame = camera.read()
    if not ret:
        print("Erreur : impossible de lire la caméra.")
        break

    # Détection avec la nouvelle API
    corners, ids, rejected = detector.detectMarkers(frame)

    if ids is not None:
        aruco.drawDetectedMarkers(frame, corners, ids)
        for i, corner in enumerate(corners):
            c = corner[0]
            cx = int((c[0][0] + c[2][0]) / 2.0)
            cy = int((c[0][1] + c[2][1]) / 2.0)
            cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)
            cv2.putText(frame, f"ID {ids[i][0]}", (cx + 10, cy),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)


    cv2.imshow("Détection ArUco", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera_close(camera)
cv2.destroyAllWindows()
