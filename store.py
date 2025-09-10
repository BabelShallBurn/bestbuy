import products

class Store:
    def __init__(self, products):
        self.products = products

    def add_product(self, product):
        """
        Adds a product to the store
        :param product: instance of products.Product
        :return:
        """
        self.products.append(product)

    def remove_product(self, product):
        """
        Removes a product from the store
        :param product: instance of products.Product
        :return:
        """
        self.products.remove(product)

    def get_total_quantity(self) -> int:
        """
        Returns the total quantity of the store
        :return total: int
        """
        total = 0
        for product in self.products:
            total += product.get_quantity()
        return total

    def get_all_products(self) -> list:
        """
        Returns a list of all products in the store
        :return active_products: list
        """
        active_products = []
        for product in self.products:
            if product.is_active():
               active_products.append(product)
        return active_products

    def order(self, shopping_list):
        total = 0
        for item in shopping_list:
            product , quantity = item
            total += product.buy(quantity)
        return total





# product_list = [products.Product("MacBook Air M2", price=1449.99, quantity=100),
#                 products.Product("Bose QuietComfort Earbuds", price=249.99, quantity=500),
#                 products.Product("Google Pixel 7", price=499.99, quantity=250),
#                ]
#
# best_buy = Store(product_list)
# products = best_buy.get_all_products()
# print(best_buy.get_total_quantity())
# print(best_buy.order([(products[0], 1), (products[1], 2)]))