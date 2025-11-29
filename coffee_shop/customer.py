from order import Order


class Customer:
    def __init__(self, name):
        self.name = name

    @property 
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Name must be a string")
        if len(value) <1 or len(value) >15:
            raise Exception("Name must be between 1 and 15 characters")
        self._name = value


    def create_order(self, coffee, price):
        """Create a new Order for the customer."""
        return Order(self, coffee, price)
    
    @classmethod
    def most_aficionado(cls, coffee):
        """Return the customer instance that has spent the most money on the provided coffee"""

        coffee_orders = [order for order in Order.all if order.coffee == coffee]
        # If no coffee was ordered return none
        if not coffee_orders:
            return None
        
        spending = {}
        for order in coffee_orders:
            customer = order.customer
            spending[customer] = spending.get(customer, 0) + order.price

        # This returns the customer with the highest spending
        return max(spending, key= spending.get)

     
     