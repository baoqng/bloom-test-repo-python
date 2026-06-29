# bloom-deps:

def calculate_tax(price, tax_rate):
    if price is None:
        raise TypeError('price is required')
    if tax_rate is None:
        raise TypeError('tax_rate is required')
    if not isinstance(price, (int, float)):
        raise TypeError('price must be a number')
    if not isinstance(tax_rate, (int, float)):
        raise TypeError('tax_rate must be a number')
    if price < 0:
        raise ValueError('price must be non-negative')
    if tax_rate < 0 or tax_rate > 1:
        raise ValueError('tax_rate must be between 0 and 1 inclusive')
    return round(price * (1 + tax_rate), 2)