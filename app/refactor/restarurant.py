print("Welcome to ABC Restaurant")

print("------ MENU ------")
print("1. Burger - 250 Tk")
print("2. Pizza  - 500 Tk")
print("3. Pasta  - 300 Tk")
print("4. Cold Coffee - 150 Tk")

choice = int(input("Select food: "))

if choice == 1:

    quantity = int(input("Enter quantity: "))
    price = 250 * quantity

    coupon = input("Enter coupon or press Enter: ")

    if coupon == "SAVE10":
        discount = price * 0.10
    else:
        discount = 0

    subtotal = price - discount
    vat = subtotal * 0.15
    total = subtotal + vat

    print("------ BILL ------")
    print("Food: Burger")
    print("Quantity:", quantity)
    print("Price:", price)
    print("Discount:", discount)
    print("VAT:", vat)
    print("Total:", total, "Tk")


elif choice == 2:

    quantity = int(input("Enter quantity: "))
    price = 500 * quantity

    coupon = input("Enter coupon or press Enter: ")

    if coupon == "SAVE10":
        discount = price * 0.10
    else:
        discount = 0

    subtotal = price - discount
    vat = subtotal * 0.15
    total = subtotal + vat

    print("------ BILL ------")
    print("Food: Pizza")
    print("Quantity:", quantity)
    print("Price:", price)
    print("Discount:", discount)
    print("VAT:", vat)
    print("Total:", total, "Tk")


elif choice == 3:

    quantity = int(input("Enter quantity: "))
    price = 300 * quantity

    coupon = input("Enter coupon or press Enter: ")

    if coupon == "SAVE10":
        discount = price * 0.10
    else:
        discount = 0

    subtotal = price - discount
    vat = subtotal * 0.15
    total = subtotal + vat

    print("------ BILL ------")
    print("Food: Pasta")
    print("Quantity:", quantity)
    print("Price:", price)
    print("Discount:", discount)
    print("VAT:", vat)
    print("Total:", total, "Tk")

else:
    print("Invalid selection")

print("Thank you for visiting!")