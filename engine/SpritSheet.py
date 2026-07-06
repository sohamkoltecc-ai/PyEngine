from .assetmanager import AssetManager


class SpriteSheet:

    def __init__(self, path, frame_width, frame_height):

        self.texture = AssetManager.load_texture(path)

        self.frame_width = frame_width
        self.frame_height = frame_height

        self.columns = self.texture.width // frame_width
        self.rows = self.texture.height // frame_height

        self.total_frames = self.columns * self.rows

    def get_frame(self, index):

        column = index % self.columns
        row = index // self.columns

        return (
            column * self.frame_width,
            row * self.frame_height,
            self.frame_width,
            self.frame_height
        )