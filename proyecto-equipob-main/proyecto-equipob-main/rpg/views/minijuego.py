import arcade
import arcade.gui
class Minijuego(arcade.View):
    def __init__(self):
        super().__init__()

        # --- Required for all code that uses UI element, a UIManager to handle the UI.

        self.manager = arcade.gui.UIManager()
        self.manager.enable()

        self.v_box = arcade.gui.UIBoxLayout(1000,1000)
        self.background_texture = arcade.load_texture("./rpg/resources/puzleEcuaciones.png")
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
        opcion1 = arcade.gui.UIFlatButton(text="2368", width=350, style=default_style)
        self.v_box.add(opcion1.with_space_around(bottom=90,right=360,top=100))
        opcion1.on_click = self.on_click_opcion1

        opcion2 = arcade.gui.UIFlatButton(text="3728", width=350, style=default_style)
        self.v_box.add(opcion2.with_space_around(bottom=90, right=360))
        opcion2.on_click = self.on_click_opcion2

        opcion3 = arcade.gui.UIFlatButton(text="1829", width=350, style=default_style)
        self.v_box.add(opcion3.with_space_around(bottom=90, right=360))
        opcion3.on_click = self.on_click_opcion3
        self.manager.add(
            arcade.gui.UIAnchorWidget(

                anchor_x="right", anchor_y="center_y", child=self.v_box
            )
        )
        self.setup()


    def setup(self):
       pass


    def on_show_view(self):
        arcade.set_background_color(arcade.color.BLUE)
        arcade.set_viewport(0, self.window.width, 0, self.window.height)

    def on_draw(self):
        arcade.start_render()
        # Dibuja la textura de fondo
        arcade.draw_texture_rectangle(
            self.window.width // 2,  # Posición x del centro de la imagen
            self.window.height // 2,  # Posición y del centro de la imagen
            self.window.width,  # Ancho de la imagen
            self.window.height,  # Alto de la imagen
            self.background_texture
        )
        self.manager.draw()


    def on_click_opcion1(self, event):
        print("show game view")
        self.window.show_view(self.window.views["game"])

    def on_click_opcion2(self, event):
        print("restart game")
        self.window.views["game"].setup()
        self.window.show_view(self.window.views["game"])

    def on_click_opcion3(self, event):
        print("restart game")
        self.window.views["game"].setup()
        self.window.show_view(self.window.views["game"])