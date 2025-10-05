import time
import random
import sys

PICKAXES = [
    {"name": "dragon_pickaxe", "level": 61, "efficiency": 0.50},
    {"name": "rune_pickaxe", "level": 41, "efficiency": 0.40},
    {"name": "adamant_pickaxe", "level": 31, "efficiency": 0.33},
    {"name": "mithril_pickaxe", "level": 21, "efficiency": 0.26},
    {"name": "black_pickaxe", "level": 11, "efficiency": 0.23},
    {"name": "steel_pickaxe", "level": 6, "efficiency": 0.20},
    {"name": "iron_pickaxe", "level": 1, "efficiency": 0.15},
    {"name": "bronze_pickaxe", "level": 1, "efficiency": 0.12},
]

ORES = [
    {"id": "copper_ore", "level": 1, "xp": 17.5, "name": "copper vein"},
    {"id": "tin_ore", "level": 1, "xp": 17.5, "name": "tin vein"},
    {"id": "iron_ore", "level": 15, "xp": 35, "name": "iron vein"},
    {"id": "coal", "level": 30, "xp": 50, "name": "coal vein"},
    {"id": "mithril_ore", "level": 55, "xp": 80, "name": "mithril vein"},
    {"id": "adamant_ore", "level": 70, "xp": 95, "name": "adamant vein"},
    {"id": "runite_ore", "level": 85, "xp": 125, "name": "runite vein"},
]

def get_best_pickaxe(player):
    for pickaxe in PICKAXES:
        if pickaxe["name"] in player.inventory and player.get_level("mining") >= pickaxe["level"]:
            return pickaxe
    return None

def mining(player, ore):
    pickaxe = get_best_pickaxe(player)
    if not pickaxe:
        print("You need a pickaxe in your inventory to mine ores.")
        return

    print(f"You swing your {pickaxe['name']} at the {ore['name']}...")
    attempt = 0
    max_attempts = 13  # base maximum

    # Higher efficiency -> fewer attempts
    max_attempts = max(5, int(max_attempts * (0.25 / pickaxe["efficiency"])))

    while attempt < max_attempts:
        if not player.can_add_to_inventory(ore["id"], 1):
            print("Your inventory is full.")
            break

        attempt += 1
        # Countdown timer
        for i in range(3, 0, -1):
            sys.stdout.write(f"\rSwinging... {i}")
            sys.stdout.flush()
            time.sleep(0.6)
        print("\r" + " " * 20, end="\r")

        level = player.get_level("mining")
        success_chance = min(0.85, pickaxe["efficiency"] + level * 0.003)

        if random.random() < success_chance:
            player.add_to_inventory(ore["id"], 1)
            player.gain_xp("mining", ore["xp"])
            print(f"You mined 1 x {ore['id']} (+{ore['xp']} XP, attempt #{attempt})")
            return
        else:
            print(f"Swing #{attempt} missed, trying again...")

    print(f"Stopped after {attempt} swings without success.")

