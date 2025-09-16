"""
Python Arcade Community RPG

An open-source RPG
"""

import arcade, pathlib

from rpg.constants import SCREEN_HEIGHT, SCREEN_TITLE, SCREEN_WIDTH
from rpg.views import LoadingView

#############################################
class MyWindow(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=True)
        self.views = {}


        arcade.resources.add_resource_handle("characters", pathlib.Path("./rpg/resources/characters").resolve())
        arcade.resources.add_resource_handle("maps",  pathlib.Path("./rpg/resources/maps").resolve())
        arcade.resources.add_resource_handle("data",  pathlib.Path("./rpg/resources/data").resolve())
        arcade.resources.add_resource_handle("sounds",  pathlib.Path("./rpg/resources/sounds").resolve())
        arcade.resources.add_resource_handle("misc",  pathlib.Path("./rpg/resources/misc").resolve())


def main():
    """Main method"""
    window = MyWindow()
    window.center_window()
    start_view = LoadingView()
    start_view.setup()
    window.show_view(start_view)
    arcade.run()


if __name__ == "__main__":
    main()
