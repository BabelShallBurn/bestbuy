class Product:
    def __init__(self, name, price, quantity):
        if not name or not price or not quantity:
            raise ValueError("Name and Price and Quantity are required")
        if not isinstance(price, float):
            raise TypeError("Price must be a float.")
        if not isinstance(quantity, int):
            raise TypeError("Quantity must be a int.")
        if not isinstance(name, str):
            raise TypeError("Name must be a string.")
        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True


    def get_quantity(self) -> int:
        """
        Returns the available quantity of the product.
        :return: int
        """
        return self.quantity


    def set_quantity(self, quantity):
        """
        Sets the available quantity of the product and sets it inactive if quantity is zero.
        :param quantity: int
        :return: int
        """
        self.quantity = quantity
        if self.get_quantity() == 0:
            self.active = False


    def is_active(self) -> bool:
        """
        check if the product is active or not
        :return: bool
        """
        return self.active


    def get_price(self) -> float:
        """
        gets the price of the product
        :return: float
        """
        return self.price


    def deactivate(self):
        """
        deactivates the product.
        """
        self.active = False


    def show(self):
        """
        prints the product details
        """
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")


    def buy(self, quantity) -> float:
        """
        Checks if the product is active or not.
        Checks if the product is available in the specified quantity.
        :param quantity: int
        :return calculated_price: float
        """
        if not self.is_active():
            raise ValueError("Product is not available.")
        if self.get_quantity() - quantity < 0:
            raise ValueError("Not enough quantity.")
        self.quantity -= quantity
        if self.get_quantity() == 0:
            self.deactivate()
        calculated_price = self.get_price() * quantity
        return calculated_price


# try:
#     bose = Product("Bose QuietComfort Earbuds", price="250", quantity=500)
#     mac = Product("MacBook Air M2", price=1450, quantity=100)
#
#     print(bose.buy(50))
#     print(mac.buy(100))
#     print(mac.is_active())
#
#     bose.show()
#     mac.show()
#
#     bose.set_quantity(1000)
#     bose.show()
# except ValueError as e:
#     print(e)

