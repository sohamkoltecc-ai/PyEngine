import pyray as rl

from .component import Component
from .assetmanager import AssetManager
from .SpritSheet import SpriteSheet


class SpriteRenderer(Component):

    def __init__(self, source):

        super().__init__()

        self.texture = None
        self.sheet = None

        # Path or SpriteSheet
        if isinstance(source, SpriteSheet):

            self.sheet = source
            self.texture = source.texture

        else:

            self.texture = AssetManager.load_texture(source)

        # Current frame
        self.frame = 0

        # Visibility
        self.visible = True

        # Draw Order
        self.sorting_layer = 0
        self.order = 0

        # Tint
        self.color = rl.WHITE

        # Alpha
        self.alpha = 255

        # Flip
        self.flip_x = False
        self.flip_y = False

        # Pivot
        self.pivot_x = 0.0
        self.pivot_y = 0.0

        # Future
        self.material = None
        self.shader = None

    def set_color(self, color):
        self.color = color

    def set_alpha(self, alpha):
        self.alpha = max(0, min(255, alpha))

    def hide(self):
        self.visible = False

    def show(self):
        self.visible = True

    def toggle(self):
        self.visible = not self.visible

    def flip_horizontal(self):
        self.flip_x = not self.flip_x

    def flip_vertical(self):
        self.flip_y = not self.flip_y