import pyray as rl


class Time:
    delta_time = 0.0
    fps = 0

    @classmethod
    def update(cls):
        cls.delta_time = rl.get_frame_time()
        cls.fps = rl.get_fps()