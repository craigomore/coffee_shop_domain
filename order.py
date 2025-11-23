"""
order.py

This file defines the Order class.
An order belongs to one customer and one coffee.
"""

class Order:
    # List that stores every Order object created
    all = []

    def __init__(self, customer, coffee, price):
        """
        Create a new Order.
        Price must be between 1.0 and 10.0 (inclusive).
        """
        self.customer = customer
        self.coffee = coffee
        self.price = price

        Order.all.append(self)

    # -------------------------
    # CUSTOMER PROPERTY
    # -------------------------
    @property
    def customer(self):
        """Return the customer for this order."""
        return self._customer

    @customer.setter
    def customer(self, value):
        """Make sure customer is a Customer object."""
        from customer import Customer
        if not isinstance(value, Customer):
            raise Exception("Customer must be a Customer object.")
        self._customer = value

    # -------------------------
    # COFFEE PROPERTY
    # -------------------------
    @property
    def coffee(self):
        """Return the coffee for this order."""
        return self._coffee

    @coffee.setter
    def coffee(self, value):
        """Make sure coffee is a Coffee object."""
        from coffee import Coffee
        if not isinstance(value, Coffee):
            raise Exception("Coffee must be a Coffee object.")
        self._coffee = value

    # -------------------------
    # PRICE PROPERTY
    # -------------------------
    @property
    def price(self):
        """Return the price for this order."""
        return self._price

    @price.setter
    def price(self, value):
        """Check that the price is a number between 1.0 and 10.0."""
        if not isinstance(value, (int, float)):
            raise Exception("Price must be a number.")
        if value < 1.0 or value > 10.0:
            raise Exception("Price must be between 1.0 and 10.0.")
        self._price = float(value)
