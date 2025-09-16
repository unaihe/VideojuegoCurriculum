import arcade
class SoundManager:
    def __init__(self):
        self.sound_on = True

    def toggle_sound(self):
        self.sound_on = not self.sound_on

    def play_sound(self, sound):
        if self.sound_on:
            arcade.play_sound(sound)