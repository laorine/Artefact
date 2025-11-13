# premier code pour simplement ouvrir la camera


import cv2

camera = None
last_frame=[]



#ouverture de camera - si name=0, on utilise la caméra par défaut 
def camera_open(name = 1):
	global camera
	camera = cv2.VideoCapture(name)
	width = camera.get(cv2.CAP_PROP_FRAME_WIDTH)
	height = camera.get(cv2.CAP_PROP_FRAME_HEIGHT)
	fps = camera.get(cv2.CAP_PROP_FPS)
	print('Camera ' + str(name) + ' opened ' + str(width)+'x'+str(height)+'@'+str(fps) )

#fermeture de la caméra
def camera_close():
	global camera
	camera.release()

#affichage de l'image -  uniquement pour vos tests sous bureau linux/win/osx ...
def camera_show_frame():
	global last_frame
	if len(last_frame)>0:
		cv2.imshow("Live", last_frame)
		last_frame = []


def grab():
    global camera, last_frame

    # lire plusieurs fois pour vider le buffer
    for i in range(7):  
        RET, frame = camera.read()

    if not RET:
        last_frame = []
        return False

    last_frame = frame
    return True


#test
camera_open()
while True:
	ok = grab()
	if not ok:
		print('No frame, aborting')
		break

	camera_show_frame()

	KEY = cv2.waitKey(1)  # wait for key press
	if KEY == ord("q"):
		break

camera_close()
cv2.destroyAllWindows()