

class WebUser():
    def __init__(self,view,notify):
        self.view = view
        self.notify = notify


    def print(self,val):
        self.notify("web","PRINT",{"value":val})

    def switch(self):
        self.notify("web","SWITCH_USER",None)