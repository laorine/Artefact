"""
Tracker ArUco - Version MINIMALE
But unique: envoyer data au serveur toutes les secondes
UNITES: cm
"""
import time
import math
import cv2
import numpy as np
from cv2 import aruco
from queue import Queue


ROBOT = None
# ---------------- FONCTIONS ----------------
class MovingAverageFilter:
    """Filtre passe-bas (moving average)"""
    def __init__(self, window_size=5):
        self.window_size = window_size
        self.values = []
    
    def update(self, value):
        self.values.append(value)
        if len(self.values) > self.window_size:
            self.values.pop(0)
        return sum(self.values) / len(self.values)
    
    def reset(self):
        self.values = []

def unwrap_angle(theta, theta_prev):
    """
    Évite les discontinuités d'angle (passage -π à +π)
    CORRIGÉ: Gère tous les cas de wraparound
    """
    if theta_prev is None:
        return theta
    
    # Normaliser la différence dans [-π, π]
    diff = theta - theta_prev
    
    # Correction du wraparound
    while diff > math.pi:
        theta -= 2 * math.pi
        diff = theta - theta_prev
    
    while diff < -math.pi:
        theta += 2 * math.pi
        diff = theta - theta_prev
    
    return theta

def marker_average_side_px(corners):
    pts = corners.reshape((4, 2))
    diffs = np.array([
        pts[2] - pts[1],
        pts[0] - pts[3]
    ])
    sides = np.linalg.norm(diffs, axis=1)
    return float(sides.mean()), pts.mean(axis=0)

def px_to_distance_cm(marker_size_cm, px_width):
    return (marker_size_cm * FOCAL_PX) / px_width if px_width > 0 else None

def pixel_to_bearing_rad(x_px):
    return math.atan((x_px - CX) / FOCAL_PX)

def estimate_pose_single_marker(corners, marker_size_cm, camera_matrix, dist_coeffs):
    """Estime la pose 3D du marqueur avec solvePnP"""
    half_size = marker_size_cm / 2.0
    obj_points = np.array([
        [-half_size,  half_size, 0],
        [ half_size,  half_size, 0],
        [ half_size, -half_size, 0],
        [-half_size, -half_size, 0]
    ], dtype=np.float32)

    img_points = corners.reshape((4, 2)).astype(np.float32)

    success, rvec, tvec = cv2.solvePnP(
        obj_points,
        img_points,
        camera_matrix,
        dist_coeffs,
        flags=cv2.SOLVEPNP_IPPE_SQUARE
    )

    if not success:
        return None, None

    # Fix avant/arrière
    if tvec[2] < 0:
        rvec = -rvec
        tvec = -tvec

    return rvec, tvec


def _normalize(v):
    """Normalise un vecteur"""
    n = np.linalg.norm(v)
    if n == 0:
        return v
    return v / n


def compute_robot_position_from_pose(xm, ym, rvec, tvec, center_x=0.0, center_y=0.0):
    """
    Calcule la position du robot dans le référentiel monde à partir de la pose du marqueur
    Version précise avec calcul 3D complet
    """
    t = tvec.reshape(3)
    r = rvec.reshape(3)

    # Matrice de rotation marqueur -> caméra
    R_mc, _ = cv2.Rodrigues(r)
    
    # Position de la caméra dans le référentiel du marqueur
    cam_pos_in_marker = - R_mc.T @ t

    # Construction du référentiel monde
    to_center = np.array([center_x - xm, center_y - ym, 0.0])
    z_world = _normalize(to_center)
    if np.linalg.norm(z_world) < 1e-6:
        z_world = np.array([1.0, 0.0, 0.0])

    up = np.array([0.0, 0.0, 1.0])
    x_world = _normalize(np.cross(up, z_world))
    if np.linalg.norm(x_world) < 1e-6:
        x_world = np.array([1.0, 0.0, 0.0])

    y_world = np.cross(z_world, x_world)
    R_mw = np.column_stack((x_world, y_world, z_world))

    # Position de la caméra dans le référentiel monde
    cam_pos_world = R_mw @ cam_pos_in_marker + np.array([xm, ym, 0.0])

    xr = float(cam_pos_world[0])
    yr = float(cam_pos_world[1])

    # Calcul du heading
    R_cm = R_mc.T
    R_wcam = R_mw @ R_cm
    forward_cam_world = R_wcam @ np.array([0.0, 0.0, 1.0])
    fxy = np.array([forward_cam_world[0], forward_cam_world[1]])
    
    if np.linalg.norm(fxy) < 1e-6:
        robot_heading = 0.0
    else:
        robot_heading = math.atan2(fxy[1], fxy[0])

    # Normaliser dans [-π, π]
    robot_heading = (robot_heading + math.pi) % (2 * math.pi) - math.pi

    return xr, yr, robot_heading


def send_pose_async(x, y, bearing_rad, heading_rad, status, visible_markers, data_lock=None,shared_data=None):
    
    # L'angle envoyé est le bearing (angle avec axe optique), pas le heading
    angle_deg = math.degrees(heading_rad) if heading_rad is not None else None
    
    marker_list = []
    for marker_id, info in visible_markers.items():
        marker_list.append({
            "id": int(marker_id),
            "type": "reference" if marker_id in REPERE_POSITIONS else "flag",
            "distance_cm": round(info["D_cm"], 1),
            "bearing_deg": round(math.degrees(info["bearing_rad"]), 1)
        })
    
    data = {
        "x": float(x) if x is not None else None,
        "y": float(y) if y is not None else None,
        "angle": float(angle_deg) if angle_deg is not None else None,
        "status": status,
        "visible_markers": marker_list,
        "timestamp": time.time()
    }
    payload = {"data": data,"markers":marker_list}
    #print(f"envoit du payload : {payload}")
    try:
        print("POSITION.PY ligne 183")
        global ROBOT
        if x != None and y != None and angle_deg != None:
            print("position calculée",[float(x),float(y),float(angle_deg)])

            if ROBOT != None:
                ROBOT.chgt_pos([float(x),float(y),float(angle_deg)])

        ### ICI ON R2CUP7RE LES DATAS
        # avec  payload
        pass

    except Exception as e:
        print(f"une erreur s'est produite : {e}")
# ---------------- BOUCLE PRINCIPALE ----------------

def execution_camera(robot=None,data_lock=False, shared_data= False):
    # ---------------- CONFIG ----------------
    global ROBOT
    ROBOT = robot
    global CAM_INDEX 
    CAM_INDEX = 0
    global SEND_INTERVAL_S 
    SEND_INTERVAL_S= 0.2

    global FRAME_W 
    FRAME_W= 640
    global FRAME_H 
    FRAME_H= 480

    global SIZE_REPERE_CM 
    SIZE_REPERE_CM= 10.0
    global SIZE_DRAPEAU_CM 
    SIZE_DRAPEAU_CM=2.0

    global REPERE_POSITIONS
    REPERE_POSITIONS= {
        1: (0.0, 150.0),
        2: (150.0, 0.0),
        3: (0.0, -150.0),
        4: (-150.0 , 0.0)
    }

    global FOCAL_PX 
    FOCAL_PX= 1225.9
    global SERVER_URL 
    SERVER_URL= "http://137.194.173.94:8080/update_position"
    
    
    # ---------------- CAMERA ----------------
    global cap 
    cap= cv2.VideoCapture(CAM_INDEX)
    global CX 
    CX= FRAME_W * 0.5
    global CY
    CY = FRAME_W * 0.5
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_W)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_H)

    global _DICT 
    _DICT= aruco.getPredefinedDictionary(aruco.DICT_6X6_50)
    global _PARAMS
    _PARAMS = aruco.DetectorParameters_create()
    # ---------------- VARIABLES ----------------
    global prev_position
    prev_position = None
    global prev_heading 
    prev_heading= 0.0
    global prev_heading_raw
    prev_heading_raw = 0.0
    global last_send_time 
    last_send_time = 0.0
    global camera_matrix
    camera_matrix = np.array([
        [FOCAL_PX, 0, CX],
        [0, FOCAL_PX, CY],
        [0, 0, 1]
    ], dtype=np.float32)
    
    global dist_coeffs
    dist_coeffs = np.zeros((5, 1), dtype=np.float32)
    global filter_x
    filter_x = MovingAverageFilter(window_size=5)
    global filter_y
    filter_y = MovingAverageFilter(window_size=5)
    global filter_heading
    filter_heading = MovingAverageFilter(window_size=3)
    print("✓ Filtres MOVING AVERAGE activés")
    
    print("fonction position démarée")
    try:
        while True:
            loop_start = time.time()
            
            ret, frame = cap.read()
            if not ret:
                print("⚠️ Impossible de lire la frame")
                time.sleep(0.01)
                continue
            
            t_now = time.time()
            
            current_visible_reperes = {}
            current_visible_flags = {}
            
            # Détection des marqueurs
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            corners_list, ids, _ = aruco.detectMarkers(gray, _DICT, parameters=_PARAMS)
            
            if ids is not None:
                ids = ids.flatten()
                for idx, marker_id in enumerate(ids):
                    corners = corners_list[idx]
                    px_width, center_px = marker_average_side_px(corners[0])
                    
                    is_repere = marker_id in REPERE_POSITIONS
                    marker_size = SIZE_REPERE_CM if is_repere else SIZE_DRAPEAU_CM
                    
                    D_cm = px_to_distance_cm(marker_size, px_width)
                    if D_cm is None:
                        continue
                    
                    bearing_rad = pixel_to_bearing_rad(center_px[0])
                    
                    info = {
                        "id": int(marker_id),
                        "D_cm": D_cm,
                        "bearing_rad": bearing_rad
                    }
                    
                    if is_repere:
                        xm, ym = REPERE_POSITIONS[marker_id]
                        info["world_x"] = xm
                        info["world_y"] = ym
                        info["corners"] = corners
                        current_visible_reperes[int(marker_id)] = info
                    elif marker_id >= 5:
                        current_visible_flags[int(marker_id)] = info
            
            # ---------- LOCALISATION (MÉTHODE PRÉCISE) -----------
            robot_candidate = None
            status = "lost"
            
            if len(current_visible_reperes) >= 1:
                # Un seul repère visible -> calcul avec solvePnP
                r = next(iter(current_visible_reperes.values()))
                xm, ym = r["world_x"], r["world_y"]
                corners = r["corners"]
                bearing = r["bearing_rad"]
                # Estimation de pose 3D
                rvec, tvec = estimate_pose_single_marker(
                    corners[0], SIZE_REPERE_CM, camera_matrix, dist_coeffs
                )
                
                if rvec is not None and tvec is not None:
                    # Calcul position robot
                    xr_raw, yr_raw, heading_raw = compute_robot_position_from_pose(
                        xm, ym, rvec, tvec
                    )
                    
                    # CORRIGÉ: Unwrap du heading AVANT le filtre
                    heading_raw = unwrap_angle(heading_raw, prev_heading_raw)
                    xr_filtered = filter_x.update(xr_raw)
                    yr_filtered = filter_y.update(yr_raw)
                    heading_filtered = filter_heading.update(heading_raw)
                    
                    robot_candidate = (xr_filtered, yr_filtered, heading_filtered)
                    robot_bearing = bearing
                    # Mise à jour des valeurs précédentes
                    prev_position = (xr_filtered, yr_filtered)
                    prev_heading_raw = heading_raw  # CORRIGÉ: Garder raw pour unwrap
                    prev_heading_filtered = heading_filtered
                    

        # ENVOI
            if (t_now - last_send_time) >= SEND_INTERVAL_S:
                all_visible = {**current_visible_reperes, **current_visible_flags}
                
                if robot_candidate:
                    x_r, y_r, heading_rad = robot_candidate
                    prev_position = (x_r, y_r)
                    prev_heading = heading_rad
                    
                    status = "tracked" if len(current_visible_reperes) > 0 else "fallback"
                    send_pose_async(x_r, y_r, robot_bearing, heading_rad, status, all_visible,data_lock=data_lock,shared_data=shared_data)
                else:
                    status = "flag_only" if len(current_visible_flags) > 0 else "lost"
                    send_pose_async(None, None, None, None, status, all_visible,data_lock=data_lock,shared_data=shared_data)
                
                last_send_time = t_now

    finally:

        cap.release()
        cv2.destroyAllWindows()

if __name__ == """__main__""" : 
    execution_camera()













