from game_constants import FoodType, ShopCosts


class BotPlayer:
    def __init__(self, map_copy):
        self.map = map_copy
        self.step = 0

    def play_turn(self, controller):
        """Fill in this function. The engine calls it once per turn."""

        # Read the game:
        # team = controller.get_team()
        # enemy = controller.get_enemy_team()
        # turn = controller.get_turn()
        # bot_ids = controller.get_team_bot_ids(team)
        # bot = controller.get_bot_state(bot_ids[0])
        # money = controller.get_team_money(team)
        # orders = controller.get_orders(team)
        # tile = controller.get_tile(team, x, y)
        # map_copy = controller.get_map(team)

        # Move one tile. dx and dy can each be -1, 0, or 1.
        # This includes sideways and diagonal movement.
        # controller.can_move(bot_id, dx, dy)
        # controller.move(bot_id, dx, dy)

        # Buy food or equipment while next to the shop:
        # controller.can_buy(bot_id, FoodType.ONIONS, shop_x, shop_y)
        # controller.buy(bot_id, FoodType.ONIONS, shop_x, shop_y)
        # controller.buy(bot_id, ShopCosts.PLATE, shop_x, shop_y)

        # Pick up, place, prepare, plate, and submit items:
        # controller.pickup(bot_id, target_x, target_y)
        # controller.place(bot_id, target_x, target_y)
        # controller.chop(bot_id, counter_x, counter_y)
        # controller.can_start_cook(bot_id, cooker_x, cooker_y)
        # controller.start_cook(bot_id, cooker_x, cooker_y)
        # controller.take_from_pan(bot_id, cooker_x, cooker_y)
        # controller.add_food_to_plate(bot_id, target_x, target_y)
        # controller.can_submit(bot_id, submit_x, submit_y)
        # controller.submit(bot_id, submit_x, submit_y)

        # Clean up and reuse dishes:
        # controller.trash(bot_id, trash_x, trash_y)
        # controller.put_dirty_plate_in_sink(bot_id, sink_x, sink_y)
        # controller.wash_sink(bot_id, sink_x, sink_y)
        # controller.take_clean_plate(bot_id, table_x, table_y)

        # Check or use the one-time map switch:
        # info = controller.get_switch_info()
        # controller.can_switch_maps()
        # controller.switch_maps()

        pass
