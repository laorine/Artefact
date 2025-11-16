

class WebUser():
    def __init__(self,global_infos,view,notify):
        self.global_infos = global_infos
        self.view = view
        self.notify = notify

    def get_user(self):
        return self.global_infos.is_web_controled


    def print(self,val):
        self.notify("web","PRINT",{"value":val})

    def switch(self):
        self.notify("web","SWITCH_USER",None)