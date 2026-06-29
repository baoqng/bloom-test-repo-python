# bloom-deps:

def filter_items(items, price=None):
    if price is None:
        return items
    return [item for item in items if item.get("price", 0) >= price]