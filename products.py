class Product:
    def __init__(self, name, price, quantity):
        if not isinstance(price, int):
            raise TypeError("Price must be a int.")
        if not isinstance(quantity, int):
            raise TypeError("Quantity must be a int.")
        if not isinstance(name, str):
            raise TypeError("Name must be a string.")
        if not name or not price or not quantity:
            raise ValueError("Name and Price and Quantity are required")
        self.name = name
        self.price = price
        self.quantity = quantity
        if quantity > 0:
            self.active = True
        else:
            self.active = False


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


    def get_price(self) -> int:
        """
        gets the price of the product
        :return: int
        """
        return self.price


    def active(self):
        """
        activates the product.
        :return:
        """
        self.active = False


    def deactivate(self):
        """
        deactivates the product.
        """
        self.active = False


    def show(self) -> str:
        """
        returns a string with product name, price and quantity available.
        :return string:
        """
        return f"{self.name}, Price: {self.price}, Quantity: {self.quantity}"


    def buy(self, quantity) -> int:
        """
        Checks if the product is active or not.
        Checks if the product is available in the specified quantity.
        :param quantity: int
        :return calculated_price: int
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
