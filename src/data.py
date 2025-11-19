

class View:

    def __init__(self):
        self.position = (0,0)
        self.wattmetre = 0

    def get(self):
        return {
            "position":self.position,
            "wattmetre":self.wattmetre
                
            }