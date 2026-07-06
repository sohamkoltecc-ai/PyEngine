import math

from .component import Component


class Transform(Component):

    def __init__(self):

        super().__init__()

        self.x = 0
        self.y = 0
        
        self.rotation = 0

        self.scale_x = 1
        self.scale_y = 1
        
        self.world_x = 0
        self.world_y = 0
        
        self.world_rotation = 0.0

        self.world_scale_x = 1.0
        self.world_scale_y = 1.0
        
    def start(self):
            pass

    def update(self):
        pass

    # -----------------------------
    # Position
    # -----------------------------

    def set_position(self, x, y):
        self.x = x
        self.y = y

    def translate(self, dx, dy):
        self.x += dx
        self.y += dy

    # -----------------------------
    # Rotation
    # -----------------------------

    def set_rotation(self, angle):
        self.rotation = angle

    def rotate(self, angle):
        self.rotation += angle

    # -----------------------------
    # Scale
    # -----------------------------

    def set_scale(self, sx, sy=None):
        self.scale_x = sx

        if sy is None:
            self.scale_y = sx
        else:
            self.scale_y = sy

    # -----------------------------
    # Direction vectors
    # -----------------------------

    @property
    def right(self):
        r = math.radians(self.world_rotation)
        return (
            math.cos(r),
            math.sin(r)
        )

    @property
    def up(self):
        r = math.radians(self.world_rotation)
        return (
            -math.sin(r),
            math.cos(r)
        )

    # -----------------------------
    # Helpers
    # -----------------------------

    @property
    def position(self):
        return (self.x, self.y)

    @property
    def world_position(self):
        return (self.world_x, self.world_y)