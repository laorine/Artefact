
class User:
    def __init__(self,name,view):
        self.name = name
        self.view = view
        self.events = []

    def add_event(self,event,data):
        self.events.append((self.name,event,data))
    
    def send_events(self): 
        #print("event sent by "+ self.name , self.events)
        events = self.events
        self.events = []    # réinitialisation de la liste (à voir si saugarde) 
        return events










    

         




    



    

    



        
                
                
