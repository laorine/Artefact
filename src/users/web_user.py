
from .user import User


class WebUser(User):
    def __init__(self,global_infos, view):
        super().__init__("web", view)
        self.global_infos = global_infos  
    
    def print(self,val):
        self.add_event("PRINT",{"value":val})

    def switch(self):
        self.add_event("SWITCH_USER",None)

    def move(self,direction):
        #dist = 15 # dist par defaut
        #deg = 45

        self.add_event("MOVE_WEB",direction)

        """"
        match direction:
            case "avant":
                self.add_event("MOVE",1)
            case "arriere":
                self.add_event("MOVE",-1)

            case "droite":
                self.add_event("TURN",-1)

            case "gauche":
                self.add_event("TURN",1)

            case "STOP":
                self.add_event("STOP",None)"""


                
            
            