from engine import Scene, SpriteRenderer, BoxCollider2D

class TileMap:

    def __init__(self, scene, tile_size=32):
        self.scene = scene
        self.tile_size = tile_size
        self.tiles = {}

    def set(self, x, y, texture_path, solid=True):

        world_x = x * self.tile_size
        world_y = y * self.tile_size

        entity = self.scene.create_entity(f"Tile_{x}_{y}")

        entity.transform.x = world_x
        entity.transform.y = world_y

        entity.add_component(SpriteRenderer(texture_path))

        if solid:
            entity.add_component(BoxCollider2D(self.tile_size, self.tile_size))

        self.tiles[(x, y)] = entity