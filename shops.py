# shops.py
from utils import display_name
from player import MAX_INVENTORY_SLOTS

class Shop:
    """Base shop class."""
    def __init__(self, name):
        self.name = name

    def show_ui(self, player):
        """Display shop UI. To be overridden in subclasses."""
        raise NotImplementedError

class ShopNPC(Shop):
    """A shop run by an NPC with items for sale."""
    def __init__(self, name, stock):
        super().__init__(name)
        self.stock = stock  # dict: item_name -> price

    def show_stock(self):
        print(f"{self.name}'s stock:")
        for item, price in self.stock.items():
            print(f"  {display_name(item, 1)}: {price} coins")

    def buy_item(self, player, item_name):
        item_key = player.get_inventory_item_name(item_name)
        if item_key is None and item_name in self.stock:
            item_key = item_name

        if item_key not in self.stock:
            print(f"{self.name} doesn't sell {item_name}.")
            return

        price = self.stock[item_key]
        if player.inventory.get("coins", 0) < price:
            print("You don't have enough coins.")
            return

        if player.can_add_to_inventory(item_key, 1):
            player.add_to_inventory(item_key, 1)
            player.add_to_inventory("coins", -price)
            print(f"You bought a {display_name(item_key,1)} for {price} coins.")
        else:
            print("Not enough inventory space!")

    def show_ui(self, player):
        """Interact with this NPC shop: immediately show stock."""
        print(f"Welcome to {self.name}! Type 'back' to return to the main menu.")
        self.show_stock()  # display stock immediately

        while True:
            command = input("> ").strip().lower()
            if command in ["back", "exit"]:
                break
            elif command.startswith("buy"):
                parts = command.split()
                if len(parts) < 2:
                    print("Usage: buy <item>")
                    continue
                item_name = parts[1]
                self.buy_item(player, item_name)
            else:
                print("Unknown command. Use 'buy <item>' or 'back'.")

# General Store (sells to player)
class GeneralStore(Shop):
    """A store that buys items from the player."""
    def __init__(self, name="General Store"):
        super().__init__(name)
        self.buy_prices = {
            "log": 5,
            "oak_log": 10,
            "willow_log": 20,
        }

    def show_buy_prices(self):
        print(f"{self.name} will buy:")
        for item, price in self.buy_prices.items():
            print(f"  {display_name(item, 1)}: {price} coins each")

    def sell_item(self, player, item_name, quantity=1):
        item_name = item_name.lower().rstrip("s")
        item_key = player.get_inventory_item_name(item_name)
        if not item_key:
            print(f"You don't have any {item_name}(s) to sell.")
            return
        if player.inventory.get(item_key, 0) < quantity:
            print(f"You don't have enough {item_name}(s) to sell.")
            return
        if item_key not in self.buy_prices:
            print(f"{self.name} doesn't want to buy {item_name}(s).")
            return

        total_price = self.buy_prices[item_key] * quantity
        if not player.can_add_to_inventory("coins", total_price):
            print("Not enough inventory space to receive coins!")
            return

        player.drop_from_inventory(item_key, quantity)
        player.add_to_inventory("coins", total_price)
        print(f"You sold {quantity} x {display_name(item_key, quantity)} for {total_price} coins.")
        player.print_inventory()

    def show_ui(self, player):
        print(f"Welcome to {self.name}! Type 'back' to return to the main menu.")
        self.show_buy_prices()

        while True:
            command = input("> ").strip().lower()
            if command in ["back", "exit"]:
                break
            elif command.startswith("sell"):
                parts = command.split()
                if len(parts) < 2:
                    print("Usage: sell <item> [quantity]")
                    continue
                item_name = parts[1]
                quantity = int(parts[2]) if len(parts) > 2 else 1
                self.sell_item(player, item_name, quantity)
            else:
                print("Unknown command. Use 'sell <item>' or 'back'.")

# Shop instances
general_store = GeneralStore()

bob = ShopNPC(
    name="Bob",
    stock={
        "bronze_axe": 16,
        "iron_axe": 56,
        "steel_axe": 200,
        "mithril_axe": 800,
    }
)

nurmof = ShopNPC(
    name="Nurmof's Pickaxe Shop",
    stock={
        "bronze_pickaxe": 1,
        "iron_pickaxe": 140,
        "steel_pickaxe": 500,
        "mithril_pickaxe": 1300,
        "adamant_pickaxe": 3200,
        "rune_pickaxe": 32000,
    }
)

# Unified shop list
shops = [general_store, bob, nurmof]

def choose_shop(player):
    """Let player pick a shop and safely return to main menu."""
    while True:
        print("\nStores:")
        for idx, shop in enumerate(shops, 1):
            print(f"{idx}. {shop.name}")
        choice = input("Choose a store number or 'back': ").strip().lower()
        if choice == "back":
            return
        if not choice.isdigit() or not (1 <= int(choice) <= len(shops)):
            print("Invalid selection.")
            continue
        shop = shops[int(choice) - 1]
        shop.show_ui(player)

