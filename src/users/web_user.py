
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
        match direction:
            case "avant":
                self.add_event("MOVE",True)
            case "arriere":
                self.add_event("MOVE",False)

            case "droite":
                self.add_event("TURN",False)

            case "gauche":
                self.add_event("TURN",False)
            
            