import pyray as rl

from .component import Component


class Camera(Component):

    def __init__(self):

        super().__init__()

        self.active = True

        self.target = None

        self.offset_x = 0
        self.offset_y = 0

        self.zoom = 1.0
        self.rotation = 0

        self.smooth = 0

        self.camera = rl.Camera2D()

    def follow(self, entity):

        self.target = entity

    def update(self):

        if self.target:

            tx = self.target.transform.world_x
            ty = self.target.transform.world_y

            if self.smooth <= 0:

                self.entity.transform.x = tx
                self.entity.transform.y = ty

            else:

                self.entity.transform.x += (tx - self.entity.transform.x) / self.smooth
                self.entity.transform.y += (ty - self.entity.transform.y) / self.smooth

        self.camera.target = rl.Vector2(
            self.entity.transform.world_x,
            self.entity.transform.world_y
        )

        self.camera.offset = rl.Vector2(
            self.offset_x,
            self.offset_y
        )

        self.camera.zoom = self.zoom

        self.camera.rotation = self.rotation