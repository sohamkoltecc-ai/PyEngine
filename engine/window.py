import pyray as rl


class Window:

    def __init__(self, title, width, height):

        self.title = title
        self.width = width
        self.height = height

    def create(self):

        rl.init_window(self.width, self.height, self.title)
        rl.set_target_fps(60)

    def running(self):

        return not rl.window_should_close()

    def close(self):

        rl.close_window()