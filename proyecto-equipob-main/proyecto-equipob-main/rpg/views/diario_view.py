import arcade
import arcade.gui
class Diario(arcade.View):
    def __init__(self):
        super().__init__()
        self.manager = arcade.gui.UIManager()
        self.manager.enable()

        self.v_box = arcade.gui.UIBoxLayout(1000,1000)
        self.background_texture = arcade.load_texture("./rpg/resources/diario.png")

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
