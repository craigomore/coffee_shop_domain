"""
customer.py

This file defines the Customer class.
A customer can place many orders and can order many coffees.
"""

from order import Order


class Customer:
    # This list keeps track of every Customer object created
    all = []

    def __init__(self, name):
        """
        Create a new Customer.
        Name must be a string between 1 and 15 characters.
        """
        self.name = name
        Customer.all.append(self)

    # -------------------------
    # NAME PROPERTY
    # -------------------------
    @property
    def name(self):
        """Return the customer's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Check that the name is valid before setting it."""
        if not isinstance(value, str):
            raise Exception("Name must be a string.")
        if len(value) < 1 or len(value) > 15:
            raise Exception("Name must be between 1 and 15 characters.")
        self._name = value

    # -------------------------
    # RELATIONSHIP METHODS
    # -------------------------
    def orders(self):
        """Return all Order objects that belong to this customer."""
        return [order for order in Order.all if order.customer is self]

    def coffees(self):
        """
        Return all Coffee objects this customer has ordered.
        Only returns each coffee once.
        """
        return list({order.coffee for order in self.orders()})

    # -------------------------
    # CREATE ORDER
    # -------------------------
    def create_order(self, coffee, price):
        """
        Create a new order for this customer.
        Returns the new Order object.
        """
        return Order(self, coffee, price)

    # -------------------------
    # MOST AFICIONADO (CLASS METHOD)
    # -------------------------
    @classmethod
    def most_aficionado(cls, coffee):
        """
        Find the customer who spent the most money on a specific coffee.
        Returns None if nobody ordered it.
        """
        money_spent = {}

        for order in Order.all:
            if order.coffee is coffee:
                # Add the price to the customer's total
                money_spent.setdefault(order.customer, 0)
                money_spent[order.customer] += order.price

        if not money_spent:
            return None

        # Return the customer with the highest total spending
        return max(money_spent, key=money_spent.get)
