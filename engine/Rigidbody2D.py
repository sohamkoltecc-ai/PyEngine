from .component import Component


class Rigidbody2D(Component):

    def __init__(self):

        super().__init__()

        self.velocity_x = 0.0
        self.velocity_y = 0.0

        self.gravity_scale = 1.0

        self.mass = 1.0

        self.drag = 0.0

        self.use_gravity = True

        self.is_kinematic = False
        
        self.is_grounded = False
        
        # NEW
        self.acceleration = 2000
        self.friction = 1500
        self.max_speed = 300

        self.jump_force = 1000

    def add_force(self, x, y):

        self.velocity_x += x / self.mass
        self.velocity_y += y / self.mass