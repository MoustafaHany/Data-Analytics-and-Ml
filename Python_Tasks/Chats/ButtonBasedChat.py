
menu = {
    "burger": 50,
    "pizza": 80,
    "pasta": 70
}

extras = {
    "cheese": 10,
    "fries": 15
}

cart = []
total = 0


def show_menu():
    print("\n🍔 MENU")
    for item, price in menu.items():
        print(f"- {item.title()} : {price} EGP")


def show_extras():
    print("\n➕ EXTRAS")
    for item, price in extras.items():
        print(f"- {item.title()} : {price} EGP")


while True:
    print("\n🤖 Welcome to Smart Restaurant")
    print("1. Order Food")
    print("2. View Cart")
    print("3. Checkout")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_menu()
        food = input("\nChoose your food: ").lower()

        if food in menu:
            price = menu[food]
            item_total = price

            print(f"\nYou selected {food.title()} - {price} EGP")

            extra_choice = input("Do you want extras? (yes/no): ").lower()

            if extra_choice == "yes":
                show_extras()
                extra = input("Choose extra: ").lower()

                if extra in extras:
                    item_total += extras[extra]
                    print(f"Added {extra.title()}")

            cart.append((food, item_total))
            total += item_total

            print(f"✔ Added to cart. Item total: {item_total} EGP")

        else:
            print("❌ Invalid choice!")

    elif choice == "2":
        print("\n🛒 YOUR CART")
        if not cart:
            print("Cart is empty!")
        else:
            for i, item in enumerate(cart, 1):
                print(f"{i}. {item[0].title()} - {item[1]} EGP")
            print(f"💰 Total: {total} EGP")

    elif choice == "3":
        print("\n📦 CHECKOUT")
        if not cart:
            print("Your cart is empty!")
        else:
            print("Order Confirmed 🎉")
            print(f"💰 Total Payment: {total} EGP")
            print("⏱ Delivery in 30 minutes")
            print("📌 Order ID: #R123")
            cart.clear()
            total = 0

    elif choice == "4":
        print("👋 Thank you for visiting!")
        break

    else:
        print("❌ Invalid option, try again!")