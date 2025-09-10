def calculate_total(cart_items):
    if not cart_items:
        return "Cart is empty."

    total = sum(price for _, price in cart_items)

    if len(cart_items) > 5:
        total *= 0.9

    return total


cart_items = []

n = int(input("Enter number of items in cart: "))
for i in range(n):
    item = input(f"Enter name of item {i+1}: ")
    price = float(input(f"Enter price of {item}: "))
    cart_items.append((item, price))

result = calculate_total(cart_items)
print("Total Price:", result)
