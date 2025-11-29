## Coffee Shop Domain Modeling

This is a Python object-oriented project that simulates a coffee shop system. It demonstrates how customers, coffees, and orders interact, including aggregate calculations and class-level methods.

---

## Overview

The Coffee Shop system allows:

- Creating customers and coffees
- Placing orders that link customers and coffees
- Retrieving all orders, customers, and coffees
- Calculating statistics like total orders and average price
- Identifying the customer who spent the most on a particular coffee

---

## How It Works

1. **Customers** can place orders for **coffees** at a specific price.
2. **Orders** are stored in a central list, making it easy to query all orders for any coffee or customer.
3. Each coffee knows:
   - How many times it has been ordered
   - Which customers have ordered it
   - The average price of its orders
4. Each customer can:
   - See all their orders
   - See all coffees they have ordered
   - Place new orders
   - Identify the customer who spent the most on a particular coffee using `most_aficionado`

---

## Example Usage

```python
from customer import Customer
from coffee import Coffee
from order import Order

# Create customers
alice = Customer("Alice")
bob = Customer("Bob")

# Create coffees
latte = Coffee("Latte")
espresso = Coffee("Espresso")

# Customers place orders
alice.create_order(latte, 5.0)
alice.create_order(latte, 4.0)
bob.create_order(latte, 3.0)
bob.create_order(espresso, 6.0)

# Query orders and statistics
print(latte.num_orders())           # Output: 3
print(latte.average_price())        # Output: 4.0
print(latte.customers())            # Output: [alice, bob]

# Find the top spender for a coffee
print(Customer.most_aficionado(latte))  # Output: alice
```
