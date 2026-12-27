def calculate_price(price, quantity, discount=0):
    if price < 0 or quantity < 0:
        raise ValueError("Invalid input")
    total = price * quantity
    return total * (1 - discount / 100)

print(calculate_price(100, 3, 0))

# Todo: demonstrate git stash