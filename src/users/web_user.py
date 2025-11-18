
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
        self.add_event("MOVE",direction)