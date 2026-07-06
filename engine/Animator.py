from .component import Component
from .Time import Time


class Animator(Component):

    def __init__(self):

        super().__init__()

        self.clips = {}

        self.current = None

        self.current_frame = 0

        self.timer = 0.0

        self.playing = False
        
        self.controller = None
        
    def set_controller(self, controller):
    
        self.controller = controller

        if controller.default_state:

            self.play(controller.default_state.clip.name)

    def add_clip(self, clip):

        self.clips[clip.name] = clip

    def play(self, name):

        if name not in self.clips:
            return

        self.current = self.clips[name]

        self.current_frame = 0

        self.timer = 0

        self.playing = True

        sprite = self.entity.sprite

        if sprite and self.current.frame_count:

            sprite.frame = self.current.frames[0]

    def stop(self):

        self.playing = False

    def update(self):

        if not self.playing:
            return

        if self.current is None:
            return

        if self.current.frame_count == 0:
            return

        self.timer += Time.delta_time

        frame_time = 1.0 / self.current.fps

        if self.timer < frame_time:
            return

        self.timer = 0

        self.current_frame += 1

        if self.current_frame >= self.current.frame_count:

            if self.current.loop:

                self.current_frame = 0

            else:

                self.current_frame = self.current.frame_count - 1

                self.playing = False

        self.entity.sprite.frame = self.current.frames[self.current_frame]
        
        if self.controller:
    
            current_state = self.controller.states[self.current.name]

            for transition in current_state.transitions:

                if transition.condition():

                    self.play(transition.to_state)

                    break