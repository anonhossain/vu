def display_products(products):
    print("\n--- Available Products ---")

    for product in products:
        print(product["name"], "-", product["price"], "BDT")


def calculate_subtotal(cart):
    subtotal = 0

    for item in cart:
        price = item["price"]
        quantity = item["quantity"]

        item_total = price * quantity
        subtotal = subtotal + item_total

    return subtotal


def calculate_discount(subtotal):
    if subtotal >= 10000:
        discount_rate = 20

    elif subtotal >= 5000:
        discount_rate = 10

    elif subtotal >= 2000:
        discount_rate = 5

    else:
        discount_rate = 0

    discount = subtotal * discount_rate / 100

    return discount


def calculate_vat(amount):
    vat_rate = 5

    vat = amount * vat_rate / 100

    return vat


def calculate_delivery(location, subtotal):
    if subtotal >= 10000:
        delivery_charge = 0

    elif location.lower() == "dhaka":
        delivery_charge = 60

    else:
        delivery_charge = 120

    return delivery_charge


def calculate_final_bill(cart, location):
    subtotal = calculate_subtotal(cart)

    discount = calculate_discount(subtotal)

    discounted_amount = subtotal - discount

    vat = calculate_vat(discounted_amount)

    delivery = calculate_delivery(location, subtotal)

    final_bill = discounted_amount + vat + delivery

    bill = {
        "subtotal": subtotal,
        "discount": discount,
        "vat": vat,
        "delivery": delivery,
        "final_bill": final_bill
    }

    return bill


def process_payment(balance, final_bill):
    if balance >= final_bill:
        remaining_balance = balance - final_bill
        payment_status = True

    else:
        remaining_balance = balance
        payment_status = False

    return payment_status, remaining_balance


def display_invoice(cart, bill):
    print("\n========== INVOICE ==========")

    for item in cart:
        name = item["name"]
        price = item["price"]
        quantity = item["quantity"]

        total = price * quantity

        print(f"{name} x {quantity} = {total} BDT")

    print("-----------------------------")
    print("Subtotal:", bill["subtotal"])
    print("Discount:", bill["discount"])
    print("VAT:", bill["vat"])
    print("Delivery:", bill["delivery"])
    print("Final Bill:", bill["final_bill"])
    print("=============================")


def main():
    customer_name = "Rahim"
    location = "Dhaka"
    balance = 10000

    products = [
        {"name": "Keyboard", "price": 1500},
        {"name": "Mouse", "price": 800},
        {"name": "Headphone", "price": 2500},
        {"name": "USB Cable", "price": 300}
    ]

    cart = [
        {"name": "Keyboard", "price": 1500, "quantity": 2},
        {"name": "Mouse", "price": 800, "quantity": 1},
        {"name": "Headphone", "price": 2500, "quantity": 1},
        {"name": "USB Cable", "price": 300, "quantity": 2}
    ]

    print("Welcome,", customer_name)

    display_products(products)

    bill = calculate_final_bill(cart, location)

    display_invoice(cart, bill)

    payment_status, remaining_balance = process_payment(
        balance, bill["final_bill"]
    )

    if payment_status:
        print("\nPayment Successful!")
        print("Remaining Balance:", remaining_balance)

    else:
        print("\nPayment Failed!")
        print("Insufficient Balance")


if __name__ == "__main__":
    main()