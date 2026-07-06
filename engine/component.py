class Component:
    
    def __init__(self):

        self.entity = None
        self.enabled = True

        self._started = False

    def start(self):
        pass

    def update(self):
        pass

    def destroy(self):
        pass