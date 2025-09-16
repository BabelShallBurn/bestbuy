import products
import store

def start(my_store):
    """
    prints main menu and calls user chosen function
    :param my_store: store.Store object
    :return:
    """
    while True:
        print("""
        Menu:
        1. List all products in the store
        2. Show total amount of products
        3. Make an order
        4. Quit 
        """)

        user_input = input("Enter your choice (1-4): ")
        try:
            if not user_input.isnumeric():
                raise ValueError("Please enter a number between 1 and 4.")
            if user_input.isnumeric():
                if not 0 <= int(user_input) <= 4:
                    raise ValueError("Please enter a number between 1 and 4.")
            if user_input == "1":
                print_inventory(my_store)
            if user_input == "2":
                print_total_inventory(my_store)
            if user_input == "3":
                place_order(my_store)
            if user_input == "4":
                print("Thank you for shopping with us")
                break
        except ValueError as e:
            print(e)


def print_inventory(my_store):
    """
    prints inventory of the store
    :param my_store: store.Store object
    :return:
    """
    product_list = my_store.get_all_products()
    print("------")
    for i, product in enumerate(product_list):
        print(f"{i + 1}. {product.show()}")
    print("------")


def print_total_inventory(my_store):
    """
    prints total inventory of the store
    :param my_store: store.Store object
    :return:
    """
    total = my_store.get_total_quantity()
    print(f"total stock: {total}")


def place_order(my_store):
    """
    Shows customer available inventory, asks for items, adds them to the shopping cart and buys them.
    :param my_store: store.Store object
    :return:
    """
    product_list = my_store.get_all_products()
    shopping_list = []
    total_price = 0
    print_inventory(my_store)
    while True:
        print("When you want to finish order, enter empty text")
        item_number = input("Wich product # do you want? ")
        quantity = input("What amount do you want? ")
        try:
            if not item_number.isnumeric() and item_number != "":
                raise ValueError("Invalid input.")
            if not quantity.isnumeric() and quantity != "":
                raise ValueError("Invalid input.")
            if item_number != "" and int(item_number) > len(product_list):
                raise ValueError("Invalid input.")
            if item_number == "" and quantity == "":
                total_price += my_store.order(shopping_list)
                print(f"Order made! Total payment: {total_price}")
                return
            shopping_list.append((product_list[int(item_number)-1], int(quantity)))
        except ValueError as e:
            print(e)



def main():
    try:
        product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                        products.Product("Google Pixel 7", price=500, quantity=250)
                        ]

        best_buy = store.Store(product_list)
        start(best_buy)
    except TypeError as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()