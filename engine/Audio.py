import pyray as rl

class Audio:

    @staticmethod
    def init():
        rl.init_audio_device()

    @staticmethod
    def play(path, volume=1.0):
        sound = rl.load_sound(path)
        rl.set_sound_volume(sound, volume)
        rl.play_sound(sound)

    @staticmethod
    def play_music(path, volume=1.0, loop=True):
        music = rl.load_music_stream(path)
        rl.play_music_stream(music)
        rl.set_music_volume(music, volume)

        return music