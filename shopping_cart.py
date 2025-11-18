# shopping_cart.py

items = {"Shoes": 1500, "Bag": 700, "Watch": 1200}
cart = []

while True:
    print("\nItems Available:")
    for i, p in items.items():
        print(i, ": ₹", p)

    product = input("Add item to cart (or 'done'): ")

    if product.lower() == "done":
        break

    if product in items:
        cart.append(items[product])
        print("Added to cart!")
    else:
        print("Item not available")

print("Total Bill: ₹", sum(cart))
