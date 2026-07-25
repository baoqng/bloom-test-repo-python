# bloom-deps:

def filterItems(items, predicate):
    """
    Filter items using a predicate function.
    
    Skips items where the predicate raises an exception.
    Returns only items where the predicate returned True without raising.
    
    Args:
        items: An iterable of items to filter
        predicate: A callable that returns True/False for each item
        
    Returns:
        A list of items where predicate returned True
    """
    result = []
    for item in items:
        try:
            if predicate(item):
                result.append(item)
        except Exception:
            # Skip items where predicate raises an exception
            continue
    return result