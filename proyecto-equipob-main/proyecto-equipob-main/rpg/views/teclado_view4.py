import arcade
import arcade.gui
class Teclado1873(arcade.View):
    def __init__(self):
        super().__init__()

        # --- Required for all code that uses UI element, a UIManager to handle the UI.

        self.manager = arcade.gui.UIManager()
        self.manager.enable()

        self.v_box = arcade.gui.UIBoxLayout(1000,1000)
        self.background_texture = arcade.load_texture("./rpg/resources/teclado1873.png")
        default_style = {
            "font_name": ("calibri", "arial"),
            "font_size": 25,
            "font_color": arcade.color.BLACK,
            "border_width": 0,

            "bg_color": arcade.color.WHITE,


            # used if button is pressed
            "bg_color_pressed": arcade.color.WHITE,
            "border_color_pressed": arcade.color.WHITE,  # also used when hovered
            "font_color_pressed": arcade.color.BLACK,
        }





    def setup(self):
       pass


    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLACK)
        arcade.set_viewport(0, self.window.width, 0, self.window.height)

    def on_draw(self):
        arcade.start_render()
        # Dibuja la textura de fondo
        arcade.draw_texture_rectangle(
            self.window.width // 2,  # Posición x del centro de la imagen
            self.window.height // 2,  # Posición y del centro de la imagen
            515,  # Ancho de la imagen
            722,  # Alto de la imagen
            self.background_texture
        )
        self.manager.draw()

    def on_key_press(self, key, _modifiers):
        if key == arcade.key.KEY_1:
            print("show game view")
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_2:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_3:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_4:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_5:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_6:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_7:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_8:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.KEY_9:
            self.window.views["game"].setup()
            self.window.show_view(self.window.views["game"])
        elif key == arcade.key.ENTER:
            self.window.show_view(self.window.views["game"])

