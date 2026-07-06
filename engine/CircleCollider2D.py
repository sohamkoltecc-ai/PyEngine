from .component import Component


class CircleCollider2D(Component):

    def __init__(self,
                 radius):

        super().__init__()

        self.radius = radius

        self.offset_x = 0
        self.offset_y = 0

        self.is_trigger = False

    @property
    def x(self):

        return self.entity.transform.world_x + self.offset_x

    @property
    def y(self):

        return self.entity.transform.world_y + self.offset_y