def calculate_price(price, quantity, discount=0):
    return price * quantity * (1 - discount / 100)

print(calculate_price(100, 3, 0))

