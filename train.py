from utils import display_name
from player import Player
from skills import woodcutting, mining

# Base training class
class Training:
    def __init__(self, name):
        self.name = name

    def start(self, player: Player):
        """Start the training activity. Must be overridden."""
        raise NotImplementedError


# ----------------- Woodcutting -----------------
class Woodcutting(Training):
    def __init__(self):
        super().__init__("Woodcutting")

    def start(self, player: Player):
        print(f"Welcome to {self.name}! Type 'back' to return.")
        while True:
            choice = input("1. Chop\n2. Stats\n> ").strip().lower()
            if choice == "back":
                break
            elif choice == "1":
                self.chop_menu(player)
            elif choice == "2":
                player.print_stats()
            else:
                print("Invalid selection. Enter 1, 2 or 'back'.")

    def chop_menu(self, player: Player):
        while True:
            print("\nTrees available to chop:")
            for idx, tree in enumerate(woodcutting.TREES, 1):
                requirement = f" (lvl {tree['level']} required)" if tree['level'] > 1 else ""
                print(f"{idx}. {display_name(tree['id'],1)}{requirement}")

            choice = input("Choose a tree number or 'back': ").strip().lower()
            if choice == "back":
                return
            if not choice.isdigit() or not (1 <= int(choice) <= len(woodcutting.TREES)):
                print("Invalid selection.")
                continue

            tree = woodcutting.TREES[int(choice)-1]
            if player.get_level("woodcutting") < tree["level"]:
                print(f"You need Woodcutting level {tree['level']} to chop {display_name(tree['id'],1)}.")
                continue

            # Pass the full dictionary to the skill function
            woodcutting.woodcutting(player, tree)


# ----------------- Mining -----------------
class Mining(Training):
    def __init__(self):
        super().__init__("Mining")

    def start(self, player: Player):
        print(f"Welcome to {self.name}! Type 'back' to return.")
        while True:
            choice = input("1. Mine\n2. Stats\n> ").strip().lower()
            if choice == "back":
                break
            elif choice == "1":
                self.mine_menu(player)
            elif choice == "2":
                player.print_stats()
            else:
                print("Invalid selection. Enter 1, 2 or 'back'.")

    def mine_menu(self, player: Player):
        while True:
            print("\nOres available to mine:")
            for idx, ore in enumerate(mining.ORES, 1):
                requirement = f" (lvl {ore['level']} required)" if ore['level'] > 1 else ""
                print(f"{idx}. {display_name(ore['id'],1)}{requirement}")

            choice = input("Choose an ore number or 'back': ").strip().lower()
            if choice == "back":
                return
            if not choice.isdigit() or not (1 <= int(choice) <= len(mining.ORES)):
                print("Invalid selection.")
                continue

            ore = mining.ORES[int(choice)-1]

            # Check level first
            if player.get_level("mining") < ore["level"]:
                print(f"You need Mining level {ore['level']} to mine {display_name(ore['id'],1)}.")
                continue

            # Pass the full dictionary to the skill function
            mining.mining(player, ore)


# ----------------- Unified Training Menu -----------------
trainings = [
    Woodcutting(),
    Mining(),
]

def choose_training(player: Player):
    """Display all available trainings and let the player pick one."""
    while True:
        print("\nTraining Menu:")
        for idx, t in enumerate(trainings, 1):
            print(f"{idx}. {t.name}")
        choice = input("Choose a training number or type 'back': ").strip().lower()

        if choice == "back":
            return
        if not choice.isdigit() or not (1 <= int(choice) <= len(trainings)):
            print("Invalid selection.")
            continue

        trainings[int(choice)-1].start(player)

