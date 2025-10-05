import time
import random
import sys

WOODCUTTING_AXES = [
    {"name": "dragon_axe", "level": 61, "efficiency": 0.50},
    {"name": "rune_axe", "level": 41, "efficiency": 0.40},
    {"name": "adamant_axe", "level": 31, "efficiency": 0.33},
    {"name": "mithril_axe", "level": 21, "efficiency": 0.26},
    {"name": "steel_axe", "level": 6, "efficiency": 0.20},
    {"name": "iron_axe", "level": 1, "efficiency": 0.15},
    {"name": "bronze_axe", "level": 1, "efficiency": 0.12},
]

TREES = [
    {"id": "log", "level": 1, "xp": 25, "name": "tree"},
    {"id": "oak_log", "level": 15, "xp": 37.5, "name": "oak tree"},
    {"id": "willow_log", "level": 30, "xp": 67.5, "name": "willow tree"},
]

def get_best_axe(player):
    for axe in WOODCUTTING_AXES:
        if axe["name"] in player.inventory and player.get_level("woodcutting") >= axe["level"]:
            return axe
    return None

def woodcutting(player, tree):
    axe = get_best_axe(player)
    if not axe:
        print("You need an axe in your inventory to chop trees.")
        return

    print(f"You swing your {axe['name']} at the {tree['name']}...")
    attempt = 0
    max_attempts = 13  # <-

    max_attempts = max(5, int(max_attempts * (0.25 / axe["efficiency"])))

    while attempt < max_attempts:
        if not player.can_add_to_inventory(tree["id"], 1):
            print("Your inventory is full.")
            break

        attempt += 1
        # Niðurteljari
        for i in range(3, 0, -1):
            sys.stdout.write(f"\rSwinging... {i}")
            sys.stdout.flush()
            time.sleep(0.6)
        print("\r" + " " * 20, end="\r")

        level = player.get_level("woodcutting")
        success_chance = min(0.85, axe["efficiency"] + level * 0.003)

        if random.random() < success_chance:
            player.add_to_inventory(tree["id"], 1)
            player.gain_xp("woodcutting", tree["xp"])
            print(f"You chopped 1 x {tree['id']} (+{tree['xp']} XP, attempt #{attempt})")
            return
        else:
            print(f"Swing #{attempt} missed, trying again...")

    print(f"Stopped after {attempt} swings without success.")

