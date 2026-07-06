import pyray as rl


class Texture:

    def __init__(self, path):
        print("Window Ready:", rl.is_window_ready())
        self.path = path
        self.texture = rl.load_texture(path)

    @property
    def width(self):
        return self.texture.width

    @property
    def height(self):
        return self.texture.height

    def unload(self):
        rl.unload_texture(self.texture)