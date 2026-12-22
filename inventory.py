
inventory = []


def add_item():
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


def view_items():
    print("\n=== ALL ITEMS ===")

    if not inventory:
        print("No items in inventory.")
        return

    for number, item in enumerate(inventory, start=1):
        print(
            f"{number}. {item['name']} - "
            f"Price: {item['price']:.2f} - "
            f"Stock: {item['quantity']}"
        )


def search_item():
    print("\n=== SEARCH ITEM ===")

    search_name = input("Enter item name to search: ").strip()

    if search_name == "":
        print("Please enter an item name!")
        return

    found = False

    for item in inventory:
        if search_name.lower() in item["name"].lower():
            print(
                f"Found: {item['name']} - "
                f"Price: {item['price']:.2f} - "
                f"Stock: {item['quantity']}"
            )
            found = True

    if not found:
        print("Item not found.")


def main():
    while True:
        print("\n=== STORE INVENTORY SYSTEM ===")
        print("1. Add New Item")
        print("2. View All Items")
        print("3. Search Item by Name")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            view_items()
        elif choice == "3":
            search_item()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
