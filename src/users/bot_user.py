
import time

from .user import User


class BotUser(User):

    def __init__(self, view):
        super().__init__("bot", view)

        self.nb = 0
    
    def think(self):

        for _ in range(4):
            self.add_event("MOVE",30)
            self.add_event("TURN",90)
        self.add_event("SWITCH_USER",None)
        
            

    #    #print("bot is thinking")
    #    time.sleep(1)
    #    if self.nb == 5:
    #         self.add_event("SWITCH_USER",None)
    #         self.nb = 0
    #    else:
    #        self.add_event("PRINT",{"value":self.nb})
    #        self.nb +=1