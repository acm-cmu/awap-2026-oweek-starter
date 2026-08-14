class BotPlayer:
    """A slow patrol bot that never completes an order."""

    def __init__(self, map_copy):
        self.map = map_copy
        self.step = 0
        self.directions = [
            (1, 0),
            (1, 0),
            (0, 1),
            (-1, 0),
            (-1, 0),
            (0, -1),
        ]

    def play_turn(self, controller):
        # Wait for two turns, then move on the third.
        if controller.get_turn() % 3 != 0:
            return

        team = controller.get_team()
        bot_ids = controller.get_team_bot_ids(team)
        if not bot_ids:
            return

        bot_id = bot_ids[0]
        dx, dy = self.directions[self.step]
        if controller.can_move(bot_id, dx, dy):
            if controller.move(bot_id, dx, dy):
                self.step = (self.step + 1) % len(self.directions)
