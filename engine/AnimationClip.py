class AnimationClip:
    
    def __init__(self, name, fps=10, loop=True):

        self.name = name
        self.fps = fps
        self.loop = loop

        self.frames = []

    def add_frame(self, frame):

        self.frames.append(frame)

    @property
    def frame_count(self):

        return len(self.frames)