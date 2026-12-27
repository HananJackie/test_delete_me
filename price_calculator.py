def calculate_price(price, quantity, discount=0, VIP=False):
    if price < 0 or quantity < 0:
        raise ValueError("Invalid input")
    total = price * quantity
    if not VIP:
        return total * (1 - discount / 100)
    else:
        return total * (1 - 2 * discount / 100)

print(calculate_price(100, 3, 0))

# Todo: demonstrate git stash