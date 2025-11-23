"""
coffee.py

This file defines the Coffee class.
A coffee can have many orders from many customers.
"""

from order import Order


class Coffee:
    # List that stores every Coffee object created
    all = []

    def __init__(self, name):
        """
        Create a new Coffee.
        Name must be at least 3 characters long.
        """
        self.name = name
        Coffee.all.append(self)

    # -------------------------
    # NAME PROPERTY
    # -------------------------
    @property
    def name(self):
        """Return the coffee name."""
        return self._name

    @name.setter
    def name(self, value):
        """Check that the name is valid before setting it."""
        if not isinstance(value, str):
            raise Exception("Coffee name must be a string.")
        if len(value) < 3:
            raise Exception("Coffee name must be at least 3 characters.")
        self._name = value

    # -------------------------
    # RELATIONSHIPS
    # -------------------------
    def orders(self):
        """Return all Order objects that include this coffee."""
        return [order for order in Order.all if order.coffee is self]

    def customers(self):
        """
        Return all Customer objects who ordered this coffee.
        Only returns each customer once.
        """
        return list({order.customer for order in self.orders()})

    # -------------------------
    # AGGREGATE METHODS
    # -------------------------
    def num_orders(self):
        """Return how many times this coffee was ordered."""
        return len(self.orders())

    def average_price(self):
        """
        Return the average price of all orders for this coffee.
        Returns 0 if there are no orders.
        """
        orders = self.orders()

        if len(orders) == 0:
            return 0

        total = sum(order.price for order in orders)
        return total / len(orders)
