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


    robot.x = int(input("X init : "))
    robot.y = int(input("Y init : "))
    robot.theta = int(input("theta init : "))


    X = int(input("x final : "))
    
    Y = int(input("y final : "))    


    print(robot.get_position())

    print("start : move")
    move(X,Y)
    print("stop : move")

    print(robot.get_position())




