import json
import os
from utils import STACKABLE_ITEMS, MAX_INVENTORY_SLOTS, normalize_item, display_name

ALL_SKILLS = ["woodcutting", "mining", "fishing"]
#Baeta vid thegar thu gerir nytt skill

class Player:
    def __init__(self, name):
        self.name = name
        self.inventory = {}  # normalized item_name -> quantity
        self.bank = {}
        self.skills = {skill:{"xp": 0, "level": 1} for skill in ALL_SKILLS}

    # --- Stats ---
    def print_stats(self):
        print(f"Player: {self.name}")
        for skill, data in self.skills.items():
            level = self.get_level(skill)
            print(f"{skill.capitalize()}: Level {level} ({data['xp']} XP)")

    def get_level(self, skill):
        xp = self.skills[skill]["xp"]
        level = 1
        while xp >= self.xp_for_level(level + 1):
            level += 1
        return level

    def xp_for_level(self, level):
        return int((level ** 3) * 0.25)

    def gain_xp(self, skill, amount):
        old_level = self.get_level(skill)
        self.skills[skill]["xp"] += amount
        new_level = self.get_level(skill)
        if new_level > old_level:
            print(f"Level up! {skill.capitalize()} is now level {new_level}!")
        print(f"You gained {amount} {skill.capitalize()} XP.")

    # --- Inventory & Bank Helpers ---
    def inventory_slots_used(self):
        return sum(1 if item in STACKABLE_ITEMS else qty for item, qty in self.inventory.items())

    def add_to_inventory(self, item_name, quantity=1):
        item_name = normalize_item(item_name)
        if item_name in STACKABLE_ITEMS:
            self.inventory[item_name] = self.inventory.get(item_name, 0) + quantity
            return True
        if quantity > (MAX_INVENTORY_SLOTS - self.inventory_slots_used()):
            return False
        self.inventory[item_name] = self.inventory.get(item_name, 0) + quantity
        return True

    def can_add_to_inventory(self, item_name, quantity=1):
        item_name = normalize_item(item_name)
        if item_name in STACKABLE_ITEMS:
            return item_name in self.inventory or self.inventory_slots_used() < MAX_INVENTORY_SLOTS
        return quantity <= (MAX_INVENTORY_SLOTS - self.inventory_slots_used())

    def get_inventory_item_name(self, item_name):
        item_name = normalize_item(item_name)
        return item_name if item_name in self.inventory else None

    def drop_from_inventory(self, item_name, quantity=1):
        item_name = normalize_item(item_name)
        if self.inventory.get(item_name, 0) < quantity:
            print(f"You don't have {quantity} x {display_name(item_name, quantity)} to drop.")
            return False
        self.inventory[item_name] -= quantity
        if self.inventory[item_name] <= 0:
            del self.inventory[item_name]
        print(f"You dropped {quantity} x {display_name(item_name, quantity)}.")
        return True

    def deposit_to_bank(self, item_name, quantity=1):
        item_name = normalize_item(item_name)
        if self.inventory.get(item_name, 0) < quantity:
            print(f"You don't have {quantity} x {display_name(item_name, quantity)} to deposit.")
            return False
        self.inventory[item_name] -= quantity
        if self.inventory[item_name] <= 0:
            del self.inventory[item_name]
        self.bank[item_name] = self.bank.get(item_name, 0) + quantity
        return True

    def withdraw_from_bank(self, item_name, quantity=1):
        item_name = normalize_item(item_name)
        if self.bank.get(item_name, 0) < quantity:
            print(f"You don't have {quantity} x {display_name(item_name, quantity)} in your bank.")
            return False
        if item_name not in STACKABLE_ITEMS and quantity > (MAX_INVENTORY_SLOTS - self.inventory_slots_used()):
            print("Not enough inventory space to withdraw those items.")
            return False
        self.bank[item_name] -= quantity
        if self.bank[item_name] <= 0:
            del self.bank[item_name]
        self.add_to_inventory(item_name, quantity)
        return True

    def get_bank_item_name(self, item_name):
        item_name = normalize_item(item_name)
        return item_name if item_name in self.bank else None

    # --- Display ---
    def _print_items(self, items, title="Items"):
        print(f"{title}:")
        if not items:
            print(f"No {title.lower()} found.")
            return
        for item, qty in items.items():
            print(f"{display_name(item, qty)}: {qty}")

    def print_inventory(self):
        self._print_items(self.inventory, "Inventory")
        print(f"Slots used: {self.inventory_slots_used()}/{MAX_INVENTORY_SLOTS}")

    def print_bank(self):
        self._print_items(self.bank, "Bank contents")

    # --- Save / Load ---
    def to_dict(self):
        return {
            "name": self.name,
            "inventory": self.inventory,
            "bank": self.bank,
            "skills": self.skills,
        }

    def save(self, filename="data/player.json"):
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, "w") as f:
            json.dump(self.to_dict(), f, indent=4)
            print("[Game saved]")

    @classmethod
    def load(cls, filename="data/player.json"):
        if not os.path.exists(filename):
            print("[No saved game found. Starting new character.]")
            return cls("Adventurer")

        with open(filename, "r") as f:
            data = json.load(f)

        player = cls(data["name"])
        player.inventory = {normalize_item(k): v for k, v in data.get("inventory", {}).items()}
        player.bank = {normalize_item(k): v for k, v in data.get("bank", {}).items()}
        saved_skills = data.get("skills", {})
        for skill in ALL_SKILLS:
            player.skills[skill] = saved_skills.get(skill, {"xp": 0, "level": 1})
        return player

