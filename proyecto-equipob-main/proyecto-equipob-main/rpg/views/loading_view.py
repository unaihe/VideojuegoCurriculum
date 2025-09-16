"""
Loading screen
"""
import arcade
from rpg.draw_bar import draw_bar
from rpg.load_game_map import load_maps
from rpg.sprites.sound_manager import SoundManager
from rpg.views.battle_view import BattleView
from rpg.views.game_view import GameView

from rpg.views.main_menu_view import MainMenuView
from rpg.views.minijuego import Minijuego
from rpg.views.settings_view import SettingsView
from rpg.views.periodico_view import Periodico
from rpg.views.teclado_view import Teclado
from rpg.views.teclado_view1 import Teclado1
from rpg.views.teclado_view2 import Teclado18
from rpg.views.teclado_view3 import Teclado187
from rpg.views.teclado_view4 import Teclado1873
from rpg.views.diario_view import Diario
from rpg.views.final1_view import Final_uno
from rpg.views.final2_view import Final_dos


class LoadingView(arcade.View):
    def __init__(self):
        super().__init__()
        self.started = False
        self.progress = 0
        self.map_list = None
        arcade.set_background_color(arcade.color.LIGHT_SKY_BLUE)
        self.background_texture = None

    def on_draw(self):
        arcade.start_render()
        if self.background_texture:
            arcade.draw_texture_rectangle(
                self.window.width // 2,  # Posición x del centro de la imagen
                self.window.height // 2,  # Posición y del centro de la imagen
                self.window.width,  # Ancho de la imagen (toma el ancho de la ventana)
                self.window.height,  # Alto de la imagen (toma el alto de la ventana)
                self.background_texture
            )
        arcade.draw_text(
            "",
            self.window.width / 2,
            self.window.height / 2,
            arcade.color.LIGHT_GRAY,
            44,
            anchor_x="center",
            anchor_y="center",
            align="center",
            width=self.window.width,
        )
        self.started = True
        draw_bar(
            current_amount=self.progress,
            max_amount=100,
            center_x=self.window.width / 2,
            center_y=20,
            width=self.window.width,
            height=10,
            color_a=arcade.color.BLACK,
            color_b=arcade.color.WHITE,
        )

    def setup(self):
        # Cargar la textura de fondo en el método setup
        self.background_texture = arcade.load_texture("./rpg/resources/Mountain_Madness.png")


    def on_update(self, delta_time: float):
        sound_manager = SoundManager()
        # Dictionary to hold all our maps
        if self.started:
            done, self.progress, self.map_list = load_maps()
            if done:

                self.window.views["game"] = GameView(self.map_list)
                self.window.views["game"].setup()
                self.window.views["main_menu"] = MainMenuView()
                self.window.views["settings"] = SettingsView(sound_manager=sound_manager)
                self.window.views["settings"].setup()
                self.window.views["battle"] = BattleView()
                self.window.views["battle"].setup()
                self.window.views["minijuego"] = Minijuego()
                self.window.views["minijuego"].setup()
                self.window.views["periodico_view"] = Periodico()
                self.window.views["periodico_view"].setup()
                self.window.views["diario_view"] = Diario()
                self.window.views["diario_view"].setup()
                self.window.views["teclado_view"] = Teclado()
                self.window.views["teclado_view"].setup()
                self.window.views["teclado1"] = Teclado1()
                self.window.views["teclado1"].setup()
                self.window.views["teclado18"] = Teclado18()
                self.window.views["teclado18"].setup()
                self.window.views["teclado187"] = Teclado187()
                self.window.views["teclado187"].setup()
                self.window.views["teclado1873"] = Teclado1873()
                self.window.views["teclado1873"].setup()
                self.window.views["final1"] = Final_uno()
                self.window.views["final1"].setup()
                self.window.views["final2"] = Final_dos()
                self.window.views["final2"].setup()

                self.window.show_view(self.window.views["game"])
