import math 

from mouvements import *


robot = Deplacements()


def move(x: float, y: float):
        """ Avance le robot en (x,y) """

        old_x, old_y, old_a = robot.get_position()

        angle = -old_a + math.degrees(math.atan2(y - old_y, x - old_x))
        angle = ((angle + 180) % 360) -180 # on normalise l'angle
        print("angle",angle)  # angle en degré

        dist = math.sqrt((old_x - x)**2 + (old_y - y)**2)
        print("dist",dist)

        robot.tourne(angle) 
        robot.avance(dist) 



if __name__ == "__main__":

    X, Y = 50, 50

    robot.x = 0
    robot.y = 0
    robot.theta = 0


    print(robot.get_position())

    print("start : move")
    move(X,Y)
    print("stop : move")

    print(robot.get_position())




