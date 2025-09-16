import arcade
import arcade.gui
class Periodico(arcade.View):
    def __init__(self):
        super().__init__()

        # --- Required for all code that uses UI element, a UIManager to handle the UI.

        self.manager = arcade.gui.UIManager()
        self.manager.enable()

        self.v_box = arcade.gui.UIBoxLayout(1000,1000)
        self.background_texture = arcade.load_texture("./rpg/resources/periodico.png")
        default_style = {
            "font_name": ("calibri", "arial"),
            "font_size": 15,
            "font_color": arcade.color.BLACK,
            "border_width": 2,
            "border_color": arcade.color.BLACK,
            "bg_color": arcade.color.SPANISH_GREEN,

            # used if button is pressed
            "bg_color_pressed": arcade.color.WHITE,
            "border_color_pressed": arcade.color.WHITE,  # also used when hovered
            "font_color_pressed": arcade.color.BLACK,
        }

        self.setup()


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
        if key == arcade.key.E:
            print("show game view")
            self.window.show_view(self.window.views["game"])
