from .window import Window
from .Renderer import Renderer
from .Time import Time
from .assetmanager import AssetManager
from .Physics import Physics
from .Layers import Layer
from .Audio import Audio
class Game:

    def __init__(self, title="Game", width=800, height=600):

        self.window = Window(title, width, height)

        self._start = None
        self._update = None
        self._draw = None
        self.scene = None
        
        Audio.init()

    # Decorator
    def start(self, func):
        self._start = func
        return func

    # Decorator
    def update(self, func):
        self._update = func
        return func

    # Decorator
    def draw(self, func):
        self._draw = func
        return func
    
    def load_scene(self, scene):
    
        self.scene = scene

    def run(self):

        self.window.create()
        
        # Call start ONCE before entering the loop
        if self._start:
            self._start()
        
        Physics.setup()

        Physics.ignore_collision(
            Layer.PLAYER,
            Layer.PLAYER
        )

        Physics.ignore_collision(
            Layer.ENEMY,
            Layer.ENEMY
        )

        Physics.ignore_collision(
            Layer.BULLET,
            Layer.BULLET
        )

        Physics.enable_collision(
            Layer.PLAYER,
            Layer.GROUND
        )

        Physics.enable_collision(
            Layer.PLAYER,
            Layer.ENEMY
        )

        Physics.enable_collision(
            Layer.BULLET,
            Layer.ENEMY
        )

        while self.window.running():

            Time.update()
            
            if self.scene:
                self.scene.update()

            if self._update:
                self._update()

            # Renderer.begin()
            
            # if self.scene:
            #     self.scene.render()

            # if self._draw:
            #     self._draw()

            # Renderer.end()
            Renderer.begin()

            if self.scene.main_camera:
                Renderer.set_camera(self.scene.main_camera)
                
            Renderer.begin_world()
            self.scene.render()
            if self.scene.main_camera:
                Renderer.end_world()

            if self._draw:
                self._draw()

            Renderer.end()
        AssetManager.unload_all()
        self.window.close()