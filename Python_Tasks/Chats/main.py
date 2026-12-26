cart = []

meals = {
    1: ("Burger 🍔", 50),
    2: ("Pizza 🍕", 80),
    3: ("Pasta 🍝", 70)
}

drinks = {
    1: ("Cola 🥤", 20),
    2: ("Orange Juice 🍊", 30),
    3: ("Water 💧", 10)
}

desserts = {
    1: ("Cake 🍰", 40),
    2: ("Ice Cream 🍨", 35),
    3: ("Donut 🍩", 25)
}

sizes = {
    1: ("Small", 0),
    2: ("Medium", 20),
    3: ("Large", 40)
}


def choose_size(base_price):
    while True:
        print("\nChoose Size:")
        print("1. Small")
        print("2. Medium (+20)")
        print("3. Large (+40)")
        print("4. Back")

        try:
            choice = int(input("Choice: "))
        except:
            print("Invalid Number!")
            continue

        if choice == 4:
            return None

        if choice in sizes:
            size_name, extra = sizes[choice]
            return size_name, base_price + extra

        print("Invalid Choice!")


def add_item(menu):
    while True:

        print()

        for key, value in menu.items():
            print(f"{key}. {value[0]} - {value[1]} EGP")

        print("4. Back")

        try:
            choice = int(input("Choose Item: "))
        except:
            print("Invalid Number!")
            continue

        if choice == 4:
            break

        if choice not in menu:
            print("Invalid Choice!")
            continue

        item_name, base_price = menu[choice]

        result = choose_size(base_price)

        if result is None:
            continue

        size_name, final_price = result

        cart.append({
            "item": item_name,
            "size": size_name,
            "price": final_price
        })

        print(f"\n✅ {item_name} ({size_name}) Added Successfully!")

        again = input(
            "Do you want another item? (yes/no): "
        ).lower()

        if again != "yes":
            break


def Meals():
    add_item(meals)


def Drinks():
    add_item(drinks)


def Desserts():
    add_item(desserts)


def ViewCart():

    print("\n🛒 YOUR CART")

    if len(cart) == 0:
        print("Cart is Empty!")
        return

    total = 0

    for i, item in enumerate(cart, start=1):
        print(
            f"{i}. {item['item']} - "
            f"{item['size']} - "
            f"{item['price']} EGP"
        )

        total += item["price"]

    print("-" * 30)
    print(f"Total = {total} EGP")


def Checkout():

    if len(cart) == 0:
        print("Cart is Empty!")
        return

    ViewCart()

    confirm = input(
        "\nConfirm Order? (yes/no): "
    ).lower()

    if confirm == "yes":

        total = sum(item["price"] for item in cart)

        print("\n🎉 Order Confirmed!")
        print(f"💰 Total Payment: {total} EGP")
        print("⏰ Delivery in 30 Minutes")

        cart.clear()


def OrderFood():

    while True:

        print("\n===== FOOD MENU =====")
        print("1. Meals 🍔")
        print("2. Drinks 🥤")
        print("3. Desserts 🍰")
        print("4. Back")

        try:
            choice = int(input("Choice: "))
        except:
            print("Invalid Number!")
            continue

        if choice == 1:
            Meals()

        elif choice == 2:
            Drinks()

        elif choice == 3:
            Desserts()

        elif choice == 4:
            break

        else:
            print("Invalid Choice!")


def main():

    print("🤖 Welcome To Fast Food Restaurant!")

    while True:

        print("\n===== MAIN MENU =====")
        print("1. Order Food")
        print("2. View Cart")
        print("3. Checkout")
        print("4. Exit")

        try:
            choice = int(input("Choice: "))
        except:
            print("Invalid Number!")
            continue

        if choice == 1:
            OrderFood()

        elif choice == 2:
            ViewCart()

        elif choice == 3:
            Checkout()

        elif choice == 4:
            print("👋 Thank You For Visiting!")
            break

        else:
            print("Invalid Choice!")


main()