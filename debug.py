"""
debug.py

This file is for trying out your classes manually.
You can run it with:

    python debug.py

Each section below tests a different part of the project.
Feel free to edit it and add your own tests!
"""

from customer import Customer
from coffee import Coffee
from order import Order

print("\n==============================")
print("  COFFEE SHOP DEBUG PROGRAM")
print("==============================\n")

# ---------------------------------------------
# 1. CREATE CUSTOMERS
# ---------------------------------------------
print("Creating customers...")

alice = Customer("Alice")
bob = Customer("Bob")

print("Customers created:")
print(" -", alice.name)
print(" -", bob.name)
print()


# ---------------------------------------------
# 2. CREATE COFFEES
# ---------------------------------------------
print("Creating coffees...")

latte = Coffee("Latte")
mocha = Coffee("Mocha")

print("Coffees created:")
print(" -", latte.name)
print(" -", mocha.name)
print()


# ---------------------------------------------
# 3. CUSTOMERS PLACE ORDERS
# ---------------------------------------------
print("Creating orders...")

order1 = alice.create_order(latte, 5.0)
order2 = alice.create_order(mocha, 6.0)
order3 = bob.create_order(latte, 4.5)

print("Orders created:")
print(f"Alice ordered {order1.coffee.name} for ${order1.price}")
print(f"Alice ordered {order2.coffee.name} for ${order2.price}")
print(f"Bob ordered {order3.coffee.name} for ${order3.price}")
print()


# ---------------------------------------------
# 4. CHECK CUSTOMER METHODS
# ---------------------------------------------
print("Checking customer methods...")

print("Alice's orders:")
for order in alice.orders():
    print(" -", order.coffee.name, f"(${order.price})")

print("\nCoffees Alice has tried:")
for coffee in alice.coffees():
    print(" -", coffee.name)
print()


# ---------------------------------------------
# 5. CHECK COFFEE METHODS
# ---------------------------------------------
print("Checking coffee methods...")

print("\nCustomers who ordered Latte:")
for customer in latte.customers():
    print(" -", customer.name)

print(f"\nTotal times Latte was ordered: {latte.num_orders()}")
print(f"Average price of Latte orders: ${latte.average_price():.2f}")
print()


# ---------------------------------------------
# 6. CHECK CLASS METHOD: MOST AFICIONADO
# ---------------------------------------------
print("Checking most_aficionado...")

best_customer = Customer.most_aficionado(latte)

if best_customer:
    print(f"The customer who spent the most on Latte is: {best_customer.name}")
else:
    print("No one has ordered this coffee yet.")
print()


# ---------------------------------------------
# DONE
# ---------------------------------------------
print("==============================")
print("  DEBUG COMPLETE")
print("==============================\n")
