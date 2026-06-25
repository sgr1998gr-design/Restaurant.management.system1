"""menu.py - Menu items."""

class Menu:
    def __init__(self):
      self.items = {}
      self.next_id = 1

    def add(self, name, category, price):
      self.items[self.next_id] = {"name": name, "category": category, "price": float(price)}
      self.next_id += 1

    def remove(self, item_id):
      if item_id in self.items:
         del self.items[item_id]
         return True
      return False

    def show (self): 
      for id, item in self.items.items():
         print (" [" + str(id) + "] " + item["name"] + "(" + item["category"] + ") - €" + str(item["price"])) 

