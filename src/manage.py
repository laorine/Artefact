import time

class Manage:

    def __init__(self,event_queue, data_queue):
        self.is_running = False
        self.event_queue = event_queue
        self.data_queue = data_queue


    def run(self):
        self.is_running = True
        while self.is_running:

            print("manager run en attente d'events")
            user, event, event_data = self.event_queue.get()  # bloquant en attendant un event

            match event:

                case "MOTORS":
                    data = self.motors_action(event)
                    self.data_queue.put(data)

                case "PRINT":
                    print("PRINT")
                    print(event_data["value"])


                case "STOP": 
                    print("Manager : STOP")
                    self.is_running = False

                case _ : 
                    print("event non reconnue") 
                    continue

            time.sleep(0.1)

    def motors_action(self,event):
        print(event)
        return "données à enregistrer"

    # ... autres fonction d'action