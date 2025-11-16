
import time

class BotUser:
    def __init__(self,view,notify):
        self.view = view
        self.notify = notify
        self.nb = 0

    def run(self):
        if self.nb == 5:
            self.notify("bot","SWITCH_USER",None)
            self.nb = 0
        else:
            time.sleep(1)
            self.notify("bot","PRINT",{"value":self.nb})
            self.nb += 1