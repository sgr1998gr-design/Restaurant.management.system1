"""orders.py - Orders."""
orders = {}
next_id = 1 

class Order:
    def __init__(self, order_id, table):
      self.order_id = order_id
      self.table = table
      self.lines = [] 

    def add_item (self, name, price, qty):
      for line in self.lines:
        if line["name"] == name:
           line["qty"] += qty
           return
      self.lines.append({"name": name, "price": price, "qty": qty})

    def total(self):
       return sum (l["price"] * l["qty"] for l in self.lines)

    def show (self):
       print (" Order #" + str(self.order_id)+ " | Table " + str(self.table))
       for l in self.lines:
          print(" " + l['name'] + " x" +  str(l["qty"]) + " = €" + str(round(l["price"] * l["qty"], 2)))
          print ("  Total: €" + str(round(self.total(),2)))

class OrderManager:
    def __init__(self):
       self.orders = {}
       self.next_id = 1
       
    def create(self, table):
       order = Order(self.next_id, table)
       self.orders[self.next_id] = order 
       self.next_id += 1
       return order.order_id

    def get(self, order_id):
       return self.orders.get(order_id)