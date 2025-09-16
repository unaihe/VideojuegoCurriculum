"""
Settings
"""
import arcade
import arcade.gui
import rpg.constants as constants


class SettingsView(arcade.View):
    def __init__(self, sound_manager):
        super().__init__()
        arcade.set_background_color(arcade.color.LIGHT_SKY_BLUE)

        self.sound_manager = sound_manager

        self.manager = arcade.gui.UIManager()
        self.manager.enable()

        self.v_box = arcade.gui.UIBoxLayout()

        default_style = {
            "font_name": ("calibri", "arial"),
            "font_size": 15,
            "font_color": arcade.color.BLACK,
            "border_width": 2,
            "border_color": None,
            "bg_color": arcade.color.LIGHT_GRAY,
            "bg_color_pressed": arcade.color.WHITE,
            "border_color_pressed": arcade.color.WHITE,
            "font_color_pressed": arcade.color.BLACK,
        }

        self.sound_button = arcade.gui.UIFlatButton(text="Sound off", width=200, style=default_style)
        self.sound_button.on_click = self.on_click_sound_off
        self.v_box.add(self.sound_button.with_space_around(bottom=20))

        self.manager.add(
            arcade.gui.UIAnchorWidget(
                anchor_x="center_x", anchor_y="center_y", child=self.v_box
            )
        )

    def on_draw(self):
        arcade.start_render()
        self.clear()
        arcade.draw_rectangle_filled(self.window.width // 2, self.window.height // 2,
                                     self.window.width, self.window.height,
                                     arcade.color.LIGHT_SKY_BLUE)
        arcade.draw_text(
            "Settings",
            self.window.width / 2,
            self.window.height - 50,
            arcade.color.ALLOY_ORANGE,
            44,
            anchor_x="center",
            anchor_y="center",
            align="center",
            width=self.window.width,
        )
        self.manager.draw()

    def on_show_view(self):
        self.manager.enable()
        arcade.set_background_color(arcade.color.LIGHT_SKY_BLUE)

    def on_hide_view(self):
        self.manager.disable()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.ESCAPE:
            self.window.show_view(self.window.views["main_menu"])

    def on_click_sound_off(self, event):
        self.sound_manager.toggle_sound()
        if self.sound_manager.sound_on:
            self.sound_button.text = "Sound off"
        else:
            self.sound_button.text = "Sound on"

    def setup(self):
        pass