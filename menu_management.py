def add_item(menu, item):
    menu.append(item)


def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
        print(f"{item} removed from menu.")
    else:
        print(f"{item} not found in menu.")


def check_item(menu, item):
    return f"{item} is available" if item in menu else f"{item} is not available"


menu = []

n = int(input("Enter number of items in the menu: "))
for i in range(n):
    item = input(f"Enter item {i+1}: ")
    menu.append(item)

print("\nInitial Menu:", menu)

while True:
    print("\n--- Restaurant Menu Management ---")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Check Availability")
    print("4. Show Menu")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item to add: ")
        add_item(menu, item)
        print(f"{item} added to menu.")

    elif choice == "2":
        item = input("Enter item to remove: ")
        remove_item(menu, item)

    elif choice == "3":
        item = input("Enter item to check: ")
        print(check_item(menu, item))

    elif choice == "4":
        print("Current Menu:", menu)

    elif choice == "5":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
