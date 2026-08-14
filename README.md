# AWAP 2026 Starter

The goal is to write a python script that cooks food, plate it, submit it, and beat the current bot. And have fun, maybe.

This is a toy challenge that you can potentially complete in ~30 minutes or however much time we give you. You shouldn't create a full blown solution; the point of this is realistically to give you guys a taste of what AWAP is so you can participate in early 2027 or take my role in acm and actually make the game (please do 2nd option please please please i want my winter break back)

## What is in this folder?

- `bots/my_bot.py`: your bot. Fill in `play_turn` and hopefully it works.
- `bots/example_bot.py`: cooks one meat, then stops. It does not solve the challenge.
- `bots/test_bot.py`: a slow patrol bot that never completes an order.
- `maps/toy_map.txt`: the toy kitchen + orders
- `src/`: the AWAP 2026 game engine. This is what was deployed last year
- `viewer/`: the optional 3D replay viewer that the team has put a lot of work in. show them some love <3 it's really great and they put hella effort into it.

## Install

Use Python 3.10 through 3.13. pygame 2.6.1 does not support 3.14 i think.

### macOS

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If `python3` is not between 3.10 and 3.13, use a command such as `python3.13` instead

### Linux

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Windows PowerShell

List the installed Python versions:

```powershell
py -0p
```

Create the environment with an installed version from 3.10 through 3.13. This example uses 3.13:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run a match

Run the example bot against the test bot:

```bash
python src/game.py --red bots/example_bot.py --blue bots/test_bot.py --map maps/toy_map.txt --turns 100 --replay replay.json
```

The example intentionally loses. It shows basic movement and cooking, but it never plates or submits food.

Run your bot against the test bot:

```bash
python src/game.py --red bots/my_bot.py --blue bots/test_bot.py --map maps/toy_map.txt --turns 100 --replay my_replay.json
```

These commands work in an activated environment on macOS, Linux, and Windows PS.

The engine prints both scores and the winner. The team with more money after 100 turns wins.

## Watch the match

### Pygame viewer: Python only

Add `--render --fps 5` to watch the match live:

```bash
python src/game.py --red bots/my_bot.py --blue bots/test_bot.py --map maps/toy_map.txt --turns 100 --replay my_replay.json --render --fps 5
```

Close the window to stop early. Raise `--fps` to make the match faster.

### 3D replay viewer: optional

The 3D viewer needs Node.js 20.19+ or 22.12+. Python is still all you need to build and run a bot.
If you don't have Node.js, just use the bad pygame version and maybe marvel at the good visualizations on your neighbor's computer.

From the starter folder:

```bash
cd viewer
npm ci
npm run dev
```

Open the local address printed by Vite. Use the file button to select `my_replay.json` from the starter folder.

Use play, speed, and the timeline to see turns. Drag to rotate the camera, scroll to zoom. The Map Maker button opens the map editor. Don't touch this for now unless you want software pain.

## How the game works

Each team has its own copy of the kitchen and its own orders.

- Both teams start with $150.
- Each team earns $1 every turn.
- Food and equipment cost money.
- A correct order earns its listed reward.
- An expired order may charge its listed penalty.
- The team with the most money at the end wins.

The toy map has eight identical orders. Each order needs exactly one chopped onion. All eight stay active for the full 100-turn match. Just lock in on cooking.

## Turns and movement

Each bot can move once and perform one action per turn. It may do both in the same turn.

```python
controller.move(bot_id, dx, dy)
```

`dx` changes the horizontal position. `dy` changes the vertical position. Each value must be `-1`, `0`, or `1`, and they cannot both be zero.

- `(1, 0)`: right
- `(-1, 0)`: left
- `(0, 1)`: up
- `(0, -1)`: down
- `(1, 1)`: diagonal up-right
- `(1, -1)`: diagonal down-right

You can move sideways and diagonally. You cannot move through a wall, station, or another bot.

Actions work on your tile or any adjacent tile, including a diagonal tile. Most commands return `True` when they work and `False` when they fail. A failed move or action still uses that turn's allowance.

## Toy map

Coordinates start at `(0, 0)` in the bottom-left. The top line of the map file has the highest `y` value.

```text
#######
#C.K.R#
#.....#
#$b..U#
#.....#
#T.S.B#
#######
```

Important coordinates:

Start: `(2, 3)`
Shop: `(1, 3)`
Counter: `(1, 5)`
Submit: `(5, 3)`

Your goal is to make and submit at least one plate containing one chopped onion. The test bot never completes an order, so just one onion is good enough.

You still need to figure out these things:

- where to stand for each action;
- how to free your hands before buying a plate;
- how to combine the chopped onion and plate;
- how to reach the submit tile; and
- how to repeat your strategy if you want a higher score.

Note that a bot can move and act during the same turn, and actions can target diagonal tiles.


## Make your bot

Open `bots/my_bot.py`. Keep the class and function names unchanged. Put your strategy inside `play_turn`.

The engine calls `play_turn` once each turn. Save progress between turns with fields such as `self.step`.

```python
class BotPlayer:
    def __init__(self, map_copy):
        self.map = map_copy
        self.step = 0

    def play_turn(self, controller):
        # Read the current state, then move or act.
        pass
```

A simple state machine works honestly pretty well:

```python
if self.step == 0:
    # Try the first part of your plan.
elif self.step == 1:
    # Continue only after the first part worked.
```

`bots/example_bot.py` shows how to structure these steps while cooking meat. Meat does not match the toy map's onion orders, so you must build the missing strategy yourself.


## Bot command reference

Get your first bot ID: 

```python
team = controller.get_team()
bot_id = controller.get_team_bot_ids(team)[0]
```

### Read the game

| Command | Result |
|---|---|
| `get_turn()` | Current turn number. |
| `get_team()` | Your team. |
| `get_enemy_team()` | The other team. |
| `get_team_bot_ids(team)` | Bot IDs belonging to a team. |
| `get_bot_state(bot_id)` | Position, team, money, held item, and current map. |
| `get_team_money(team)` | A team's current money. |
| `get_orders(team)` | Orders, rewards, deadlines, and active status. |
| `get_map(team)` | A safe copy of a team's map. |
| `get_tile(team, x, y)` | A safe copy of one tile. |

### Move and buy

| Command | What it does |
|---|---|
| `can_move(bot_id, dx, dy)` | Checks a move without using it. |
| `move(bot_id, dx, dy)` | Moves one tile. |
| `can_buy(bot_id, item, x, y)` | Checks a purchase at a nearby shop. |
| `buy(bot_id, item, x, y)` | Buys an item. Your hands must be empty. |

Import shop choices at the top of your bot:

```python
from game_constants import FoodType, ShopCosts

FoodType.EGG
FoodType.ONIONS
FoodType.MEAT
FoodType.NOODLES
FoodType.SAUCE
ShopCosts.PLATE
ShopCosts.PAN
```

### Handle food and equipment

| Command | What it does |
|---|---|
| `pickup(bot_id, x, y)` | Picks up an item from a counter, cooker, or box. |
| `place(bot_id, x, y)` | Places the held item on a valid station. |
| `trash(bot_id, x, y)` | Discards food or empties a plate or pan. |
| `chop(bot_id, x, y)` | Chops food on a counter. Your hands must be empty. |
| `can_start_cook(bot_id, x, y)` | Checks whether held food can enter a cooker. |
| `start_cook(bot_id, x, y)` | Places held cookable food in the cooker's pan. |
| `take_from_pan(bot_id, x, y)` | Takes food from a cooker's pan. |
| `add_food_to_plate(bot_id, x, y)` | Combines held food with a plate, or a held plate with food. |
| `can_submit(bot_id, x, y)` | Checks for a clean held plate beside a submit tile. |
| `submit(bot_id, x, y)` | Submits a plate that exactly matches an active order. |

Placing cookable food directly on a cooker also starts cooking. Food is cooked after 20 turns and burnt after 40 turns.

Preparation rules:

| Food | Required preparation |
|---|---|
| Egg | Cooked |
| Onion | Chopped |
| Meat | Chopped and cooked |
| Noodles | None |
| Sauce | None |

### Wash plates

| Command | What it does |
|---|---|
| `put_dirty_plate_in_sink(bot_id, x, y)` | Puts a held dirty plate in a sink. |
| `wash_sink(bot_id, x, y)` | Washes the next dirty plate for one turn. |
| `take_clean_plate(bot_id, x, y)` | Takes a clean plate from a sink table. |

A submitted plate goes to that kitchen's sink automatically. Wash for two turns, then take the clean plate from the sink table.

### Switch kitchens

| Command | What it does |
|---|---|
| `get_switch_info()` | Shows the switch window and switch status. |
| `can_switch_maps()` | Checks whether your team may switch now. |
| `switch_maps()` | Moves your whole team to the other kitchen once. |

Switching does not use a move or action. Work done in the other kitchen affects that kitchen's owner. The toy challenge disables switching, but full AWAP maps can use it.

## Map symbols

| Symbol | Tile |
|---:|---|
| `.` | Floor |
| `#` | Wall |
| `C` | Counter |
| `K` | Cooker with a pan |
| `S` | Sink |
| `T` | Clean plate table |
| `R` | Trash |
| `U` | Submit |
| `$` | Shop |
| `B` | Storage box |
| `b` | Bot spawn |

The viewer's model credits are listed in `viewer/README.md`.
