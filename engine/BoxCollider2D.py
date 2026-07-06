from .component import Component


class BoxCollider2D(Component):

    def __init__(self,
                 width,
                 height,
                 is_trigger = False):

        super().__init__()

        self.width = width
        self.height = height

        self.offset_x = 0
        self.offset_y = 0

        self.is_trigger = is_trigger

    @property
    def left(self):

        return self.entity.transform.world_x + self.offset_x

    @property
    def right(self):

        return self.left + self.width

    @property
    def top(self):

        return self.entity.transform.world_y + self.offset_y

    @property
    def bottom(self):

        return self.top + self.height