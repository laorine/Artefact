import queue

class ProcessManager:
    def __init__(self,shared_view,data_queue):
        self.data_queue = data_queue
        self.shared_view = shared_view



    def run(self):

        try:

            data = self.data_queue.get_nowait()
            print(data)
        except queue.Empty:
            pass