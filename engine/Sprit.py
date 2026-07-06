from .Texture import Texture
from .Renderer import Renderer


class Sprite:

    def __init__(self, path):

        self.texture = Texture(path)

        self.x = 0
        self.y = 0

        self.rotation = 0

        self.scale_x = 1
        self.scale_y = 1

        self.visible = True

    def draw(self):

        if not self.visible:
            return

        Renderer.sprite(
            self.texture,
            self.x,
            self.y,
            self.rotation,
            self.scale_x,
            self.scale_y
        )