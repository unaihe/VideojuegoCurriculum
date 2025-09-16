import arcade

from rpg.constants import MESSAGE_BOX_FONT_SIZE, MESSAGE_BOX_MARGIN


class MessageBox:
    def __init__(self, view, message):
        self.message = message
        self.view = view
        self.width = 500
        self.height = 50

    def on_draw(self):
        cx = self.view.window.width / 2
        margin_bottom = 80
        cy = self.height / 2 + margin_bottom

        arcade.draw_rectangle_filled(
            cx,
            cy,
            self.width + MESSAGE_BOX_MARGIN * 7,
            self.height + MESSAGE_BOX_MARGIN * 4.2,
            arcade.color.WHITE,
        )
        arcade.draw_rectangle_outline(
            cx,
            cy,
            self.width + MESSAGE_BOX_MARGIN * 7,
            self.height + MESSAGE_BOX_MARGIN * 4.2,
            arcade.color.LIGHT_GRAY,
            4,
        )

        arcade.draw_text(
            self.message,
            cx,
            cy,
            arcade.color.BLACK,
            MESSAGE_BOX_FONT_SIZE,
            anchor_x="center",
            anchor_y="center",
            align="center",
            width=700,
        )

    def on_key_press(self, _key, _modifiers):
        self.view.close_message_box()
