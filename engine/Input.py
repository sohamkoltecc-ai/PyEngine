import pyray as rl


class Input:

    @staticmethod
    def key_down(key):
        return rl.is_key_down(key)

    @staticmethod
    def key_pressed(key):
        return rl.is_key_pressed(key)

    @staticmethod
    def key_released(key):
        return rl.is_key_released(key)

    @staticmethod
    def key_up(key):
        return rl.is_key_up(key)

    @staticmethod
    def mouse_position():
        return rl.get_mouse_position()

    @staticmethod
    def mouse_x():
        return rl.get_mouse_x()

    @staticmethod
    def mouse_y():
        return rl.get_mouse_y()

    @staticmethod
    def mouse_button_down(button):
        return rl.is_mouse_button_down(button)

    @staticmethod
    def mouse_button_pressed(button):
        return rl.is_mouse_button_pressed(button)