cart = []

while True:
    print("\n===== SHOPPING CART SYSTEM =====")
    print("1. Add Item")
    print("2. View Cart")
    print("3. Remove Item")
    print("4. Total Items")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item name: ")
        cart.append(item)
        print("Item added successfully!")

    elif choice == "2":
        if len(cart) == 0:
            print("Cart is empty.")
        else:
            print("Items in Cart:")
            for item in cart:
                print("-", item)

    elif choice == "3":
        item = input("Enter item to remove: ")

        if item in cart:
            cart.remove(item)
            print("Item removed successfully!")
        else:
            print("Item not found.")

    elif choice == "4":
        print("Total items in cart:", len(cart))

    elif choice == "5":
        print("Thank you for using Shopping Cart System!")
        break

    else:
        print("Invalid Choice!")