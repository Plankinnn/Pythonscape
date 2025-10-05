from player import Player, MAX_INVENTORY_SLOTS
import skills
from utils import display_name
from shops import choose_shop  # unified shop system
from train import choose_training  # unified training system


def run_game():
    player = Player.load()
    print("Welcome to the Old School PythonScape!")
    print("Type 'help' at any time for a list of commands.\n")

    while True:
        command = input("> ").strip().lower()
        if not command:
            continue

        # Help
        if command == "help":
            print("\nAvailable commands:")
            print("  stats      - Show your skills and levels")
            print("  inventory  - Show your inventory")
            print("  bank       - Access your bank")
            print("  train      - Work towards your Max cape")
            print("  store      - Visit a shop")
            print("  save       - Save your game")
            print("  exit       - Quit game\n")

        # Exit
        elif command in ["exit", "quit"]:
            print("Connection lost attempting to reestablish...")
            break

        # Stats
        elif command == "stats":
            player.print_stats()

        # Give a bronze axe (testing)
        elif command == "giveaxe":
            player.add_to_inventory("bronze_axe", 1)
            print("Bronze axe added to your inventory.")

        # Inventory
        elif command == "inventory":
            print("Inventory:")
            for item, qty in sorted(
                player.inventory.items(),
                key=lambda x: (x[0] != "coins", x[0])
            ):
                print(f"{display_name(item, qty)}: {qty}")
            print(f"Slots used: {player.inventory_slots_used()}/{MAX_INVENTORY_SLOTS}")

        # Drop item
        elif command.startswith("drop"):
            parts = command.split()
            if len(parts) < 2:
                print("Drop what? Usage: drop <item_name> [quantity]")
                continue
            item_name = parts[1]
            quantity = int(parts[2]) if len(parts) > 2 else 1
            resolved_name = player.get_inventory_item_name(item_name)
            if resolved_name:
                player.drop_from_inventory(resolved_name, quantity)
            else:
                print(f"You don't have any {item_name} in your inventory.")

        # Bank
        elif command.startswith("bank"):
            parts = command.split()
            if len(parts) == 1:
                player.print_bank()
                continue
            if len(parts) == 2 and parts[1] == "help":
                print("Bank commands:")
                print("  bank - view your bank contents")
                print("  bank deposit <item> <quantity> - Deposit items")
                print("  bank withdraw <item> <quantity> - Withdraw items")
                continue
            if len(parts) != 4:
                print("Invalid bank command. Usage: bank <deposit|withdraw> <item> <quantity>")
                continue

            action, item_input, qty_str = parts[1], parts[2], parts[3]
            if not qty_str.isdigit() or int(qty_str) <= 0:
                print("Quantity must be a positive integer.")
                continue
            quantity = int(qty_str)

            if action == "deposit":
                inv_key = player.get_inventory_item_name(item_input)
                if not inv_key or player.inventory.get(inv_key, 0) < quantity:
                    print(f"You don't have enough {item_input} in your inventory.")
                    continue
                player.deposit_to_bank(inv_key, quantity)
                print(f"You deposited {quantity} x {inv_key} into your bank.")

            elif action == "withdraw":
                bank_key = player.get_bank_item_name(item_input)
                if not bank_key or player.bank.get(bank_key, 0) < quantity:
                    print(f"You don't have enough {item_input} in your bank.")
                    continue
                success = player.withdraw_from_bank(bank_key, quantity)
                if success:
                    print(f"You withdrew {quantity} x {bank_key} from your bank.")
                else:
                    print("Your inventory is too full to withdraw those items.")
            else:
                print("Unknown bank action. Use 'deposit' or 'withdraw'.")

        # Shops
        elif command == "store":
            choose_shop(player)

        # Training
        elif command == "train":
            choose_training(player)

        # Save
        elif command == "save":
            player.save()

        # Unknown command
        else:
            print("Unknown command. Try 'help' for a list of commands.")

