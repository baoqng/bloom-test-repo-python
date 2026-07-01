# bloom-deps:

def filterItems(items, predicate):
    result = []
    for item in items:
        try:
            if predicate(item):
                result.append(item)
        except Exception:
            pass
    return result