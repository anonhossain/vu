def calculate_total(price, quantity):
    total = price * quantity
    return total


def calculate_discount(total, discount):
    amount = total * discount / 100
    return total - amount


def main():
    price = 500
    quantity = 3
    discount = 10

    total = calculate_total(price, quantity)

    final_bill = calculate_discount(discount = discount, total = total)

    print("Final Bill:", final_bill)


main()