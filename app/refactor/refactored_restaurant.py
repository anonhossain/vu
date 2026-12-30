class Menu:

    def __init__(self):
        self.__items = {
            1: ("Burger", 250),
            2: ("Pizza", 500),
            3: ("Pasta", 300),
            4: ("Cold Coffee", 150)
         
        }

    def show_menu(self):
        print("Welcome to ABC Restaurant")
        print("------ MENU ------")

        for key, item in self.__items.items():
            print(f"{key}. {item[0]} - {item[1]} Tk")

    def select_food(self):
        while True:
            choice = int(input("Select food: "))

            if choice in self.__items:
                return self.__items[choice]

            print("Invalid selection. Try again.")


class Order:

    def __init__(self, item):
        self.__food = item[0]
        self.__price = item[1]
        self.__quantity = 0

    def take_quantity(self):
        while True:
            self.__quantity = int(input("Enter quantity: "))

            if self.__quantity > 0:
                break

            print("Invalid quantity. Try again.")

    def calculate_price(self):
        return self.__price * self.__quantity

    def get_food(self):
        return self.__food

    def get_quantity(self):
        return self.__quantity


class Discount:

    def __init__(self):
        self.__coupons = {
            "SAVE10": 0.10,
            "SAVE20": 0.20,
            "SAVE30": 0.30
        }

    def __get_coupon(self):
        return input("Enter coupon or press Enter: ").upper()

    def __get_discount_rate(self, coupon):
        return self.__coupons.get(coupon, 0)

    def apply_discount(self, price):
        coupon = self.__get_coupon()
        rate = self.__get_discount_rate(coupon)
        discount = price * rate

        return discount


class Billing:

    def __init__(self, price, discount):
        self.__price = price
        self.__discount = discount
        self.__vat_rate = 0.15

    def __calculate_subtotal(self):
        return self.__price - self.__discount

    def calculate_vat(self):
        subtotal = self.__calculate_subtotal()
        vat = subtotal * self.__vat_rate

        return vat

    def calculate_total(self):
        subtotal = self.__calculate_subtotal()
        vat = self.calculate_vat()
        total = subtotal + vat

        return total


class Invoice:

    def __init__(self, order, price, discount, vat, total):
        self.__order = order
        self.__price = price
        self.__discount = discount
        self.__vat = vat
        self.__total = total

    def __print_header(self):
        print("\n========================")
        print("     ABC RESTAURANT")
        print("========================")

    def __print_details(self):
        print("Food:", self.__order.get_food())
        print("Quantity:", self.__order.get_quantity())
        print("Price:", self.__price)
        print("Discount:", self.__discount)
        print("VAT:", self.__vat)
        print("Total:", self.__total, "Tk")

    def __print_footer(self):
        print("========================")
        print("Thank you for visiting!")

    def generate_bill(self):
        self.__print_header()
        self.__print_details()
        self.__print_footer()


def main():

    # Menu
    menu = Menu()
    menu.show_menu()
    item = menu.select_food()

    # Order
    order = Order(item)
    order.take_quantity()
    price = order.calculate_price()

    # Discount
    discount_system = Discount()
    discount = discount_system.apply_discount(price)

    # Billing
    billing = Billing(price, discount)
    vat = billing.calculate_vat()
    total = billing.calculate_total()

    # Invoice
    invoice = Invoice(order, price, discount, vat, total)
    invoice.generate_bill()


if __name__ == "__main__":
    main()