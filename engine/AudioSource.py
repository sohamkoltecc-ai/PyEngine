import pyray as rl
from .component import Component
class AudioSource(Component):
    
    def __init__(self, clip_path, volume=1.0):
        super().__init__() 
        self.clip_path = clip_path
        self.volume = volume

    def play(self):
        sound = rl.load_sound(self.clip_path)
        rl.set_sound_volume(sound, self.volume)
        rl.play_sound(sound)