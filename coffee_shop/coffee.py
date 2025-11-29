from order import Order


class Coffee:
    def __init__(self, name):
        self.name = name

    @property
    def name (self):
        return self._name
    
    @name.setter
    def name (self, value):
        if not isinstance(value, str):
            raise Exception("Coffee name must be a string")
        if len(value) < 3:
            raise Exception("Coffee name must be at least 3 characters long")
        self._name = value

    def orders(self):
        """Return all Order instances for this coffee"""
        return[order for order in Order.all if order.coffee == self]
    
    def customers(self):
        """Return unique Customer instances who ordered this coffee"""
        return list({order.customer for order in self.orders()})
    
    def num_orders(self):
        """Return how many coffee orders are"""
        return len(self.orders())

    def average_price(self):
        """Return the average price of all coffee orders"""
        orders = self.orders()

        if len(orders) == 0:
            return 0
    
        total = sum(order.price for order in orders)
        return total / len(orders)
