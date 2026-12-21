inventory = []

print("=== STORE INVENTORY SYSTEM ===")
while True:
    name = input("Enter item name: ").strip()

    if name == "":
        print("Item name cannot be empty!")
        continue

    break

while True:
    try:
        price = float(input("Enter item price: "))
        if price < 0:
            print("Price cannot be negative!")
            continue
        break
    except ValueError:
        print("Please enter a valid price!")

while True:
    try:
        quantity = int(input("Enter item quantity: "))
        if quantity < 0:
            print("Quantity cannot be negative!")
            continue
        break
    except ValueError:
        print("Please enter a valid quantity!")

item = {
    "name": name,
    "price": price,
    "quantity": quantity
}

inventory.append(item)

print("Item added successfully!")
print(inventory)