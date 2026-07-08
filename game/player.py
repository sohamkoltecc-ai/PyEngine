from engine import Component, Time, Input, Key, Rigidbody2D, Audio


class Player(Component):


    def __init__(self):

        super().__init__()

    def start(self):
        print("Spin Started")
        self.rb = self.entity.get_component(Rigidbody2D)
        # jump helpers
        self.coyote_time = 0.1
        self.coyote_timer = 0

        self.jump_buffer_time = 0.1
        self.jump_buffer = 0


    def update(self):

        #self.entity.transform.rotation += 1 
        
        dt = Time.delta_time
        
        move = 0

        if Input.key_down(Key.A):
            move = -1
        elif Input.key_down(Key.D):
            move = 1

        # ------------------------
        # SMOOTH HORIZONTAL MOVE
        # ------------------------

        target_speed = move * self.rb.max_speed

        self.rb.velocity_x += (target_speed - self.rb.velocity_x) * 10 * dt

        # ------------------------
        # COYOTE TIME
        # ------------------------

        if self.rb.is_grounded:
            self.coyote_timer = self.coyote_time
        else:
            self.coyote_timer -= dt

        # ------------------------
        # JUMP BUFFER
        # ------------------------

        if Input.key_pressed(Key.SPACE):
            self.jump_buffer = self.jump_buffer_time
            Audio.play("assets/jump.wav", 0.5)

        else:
            self.jump_buffer -= dt

        # ------------------------
        # JUMP EXECUTION
        # ------------------------

        if self.jump_buffer > 0 and self.coyote_timer > 0:
            self.rb.velocity_y = -10000
            self.jump_buffer = 0
            self.coyote_timer = 0
            
    
    def on_collision_enter(self, collision):
    
        print("Hit:", collision.other.name)
            
    def on_trigger_enter(self, collision):
        print("Picked:", collision.other.name)
        
    def destroy(self):

        print("Spin Destroyed")
