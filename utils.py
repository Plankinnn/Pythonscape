STACKABLE_ITEMS = {"coins", "arrows", "runes", "feathers"}
MAX_INVENTORY_SLOTS = 28

def normalize_item(item_name: str) -> str:
    """Normalize to consistent inventory keys."""
    name = item_name.lower().strip()
    alias_map = {
        "coin": "coins", "coins": "coins",
        "arrow": "arrows", "arrows": "arrows",
        "rune": "runes", "runes": "runes",
        "feather": "feathers", "feathers": "feathers"
    }
    if name in alias_map:
        return alias_map[name]
    return name[:-1] if name.endswith("s") else name

def display_name(item_name: str, qty: int) -> str:
    """Format nicely for printing."""
    key = item_name.lower()
    if key in STACKABLE_ITEMS:
        return key.capitalize()
    words = key.split("_")
    name = " ".join(w.capitalize() for w in words)
    return name + ("s" if qty > 1 else "")

