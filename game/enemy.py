from engine import Component, Time, Input, Key


class Enemy(Component):


    def __init__(self):

        super().__init__()

    def start(self):
        print("Spin Started")


    def update(self):
        if Input.key_down(Key.L):
            self.entity.transform.rotation += 1 
            
        if Input.key_down(Key.P):
            self.entity.transform.scale_x -= 0.1
            self.entity.transform.scale_y -= 0.1
        if Input.key_down(Key.O):
            self.entity.transform.scale_x += 0.1
            self.entity.transform.scale_y += 0.1
        
        if Input.key_down(Key.LEFT):
            self.entity.transform.x -= 1  
        if Input.key_down(Key.RIGHT):
            self.entity.transform.x += 1 
        if Input.key_down(Key.UP):
            self.entity.transform.y -= 1  
        if Input.key_down(Key.DOWN):
            self.entity.transform.y += 1 
            

    def destroy(self):

        print("Spin Destroyed")