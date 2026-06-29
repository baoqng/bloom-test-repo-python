# bloom-deps:

def filter_by_price(products, min_price=None, max_price=None):
    result = []
    for product in products:
        price = product.get('price')
        if price is None:
            continue
        if min_price is not None and price < min_price:
            continue
        if max_price is not None and price > max_price:
            continue
        result.append(product)
    return result