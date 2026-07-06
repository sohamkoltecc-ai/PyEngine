from .Texture import Texture


class AssetManager:

    _textures = {}

    @classmethod
    def load_texture(cls, path):

        if path in cls._textures:
            return cls._textures[path]

        texture = Texture(path)

        cls._textures[path] = texture

        return texture

    @classmethod
    def unload_texture(cls, path):

        if path not in cls._textures:
            return

        cls._textures[path].unload()

        del cls._textures[path]

    @classmethod
    def unload_all(cls):

        for texture in cls._textures.values():
            texture.unload()

        cls._textures.clear()