import products

class Store:
    def __init__(self, products):
        if not isinstance(products, list):
            raise TypeError("Products needs to be a list.")
        self.products = products

    def add_product(self, product):
        """
        Adds a product to the store
        :param product: instance of products.Product
        :return:
        """
        product_list = Store.get_all_products()
        if not isinstance(product, products.Product):
            raise TypeError("Product needs to be a product.")
        for item in product_list:
            if item.name == product.name:
                raise ValueError("Product is already in in stock.")
        self.products.append(product)

    def remove_product(self, product):
        """
        Removes a product from the store
        :param product: instance of products.Product
        :return:
        """
        product_list = Store.get_all_products()
        is_in_stock = False
        for item in product_list:
            if item.name == product.name:
                is_in_stock = True
        if not is_in_stock:
            raise ValueError("Product not found")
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
