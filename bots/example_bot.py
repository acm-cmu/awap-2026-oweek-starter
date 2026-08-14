from game_constants import FoodType


class BotPlayer:
    """Prepare and cook one meat, then stop."""

    def __init__(self, map_copy):
        self.map = map_copy
        self.step = 0

    def play_turn(self, controller):
        team = controller.get_team()
        bot_ids = controller.get_team_bot_ids(team)
        if not bot_ids:
            return

        bot_id = bot_ids[0]
        shop = (1, 3)
        counter = (1, 5)
        cooker = (3, 5)

        # Buy meat from the shop beside the starting tile.
        if self.step == 0:
            if controller.buy(bot_id, FoodType.MEAT, *shop):
                self.step = 1

        # Move next to the counter and place the meat.
        elif self.step == 1:
            if controller.move(bot_id, 0, 1):
                if controller.place(bot_id, *counter):
                    self.step = 2

        # Meat must be chopped before it can fill an order.
        elif self.step == 2:
            if controller.chop(bot_id, *counter):
                self.step = 3

        elif self.step == 3:
            if controller.pickup(bot_id, *counter):
                self.step = 4

        # The cooker is diagonally adjacent. It already contains a pan.
        elif self.step == 4:
            if controller.start_cook(bot_id, *cooker):
                self.step = 5

        # Cooking takes several turns. Read the cooker instead of guessing.
        elif self.step == 5:
            tile = controller.get_tile(team, *cooker)
            pan = getattr(tile, "item", None)
            meat = getattr(pan, "food", None)
            if meat is not None and meat.cooked_stage == 1:
                if controller.take_from_pan(bot_id, *cooker):
                    self.step = 6

        # There is deliberately no plating or submission code.
        elif self.step == 6:
            return
