def calculate_price(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError("Invalid input")
    total = price * quantity
    return total

print(calculate_price(100, 3))
