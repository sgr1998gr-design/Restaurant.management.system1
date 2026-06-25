"""main.py - Run rhis to start the restaurant system """

from menu import Menu
from orders import OrderManager
from billing import BillManager

menu = Menu()
order_m = OrderManager()
bill_m = BillManager()


menu.add ("Bruschetta", "Starter", 3.49)
menu.add ("Pasta aglio e olio", "Main Dish", 10.99)
menu.add ("Tiramisu", "Dessert", 4.99)
menu.add ("Apperol Spritz", "Drink", 3.99)

while True:
    print ("1.Menu 2. Orders 3. Billing 0.Exit")
    choice = input ("> ")
    
    if choice == "1":
        menu.show()
        name = input("Add item or skip: ")
        if name:
            menu.add(name, input("Category: "), float(input("Price: ")))
            
    elif choice == "2":
        try:
            oid = order_m.create(int(input("table number: ")))
        except ValueError: 
            print ("Please enter number")
            continue
        print("Order #" + str(oid)+ " created. Add items: ")
        while True: 
            menu.show()
            item_id = input ("item ID or finish) : ")
            if not item_id:
                break 
            item = menu.items[int(item_id)]
            order = order_m.get(oid)
            order.add_item(item["name"], item["price"], int(input("qty: ")))
        order_m.get(oid).show()
    elif choice == "3":
        oid = int(input("Order ID to bill"))
        order = order_m.get(oid) 
        order.show()
        bid = bill_m.create(order, float(input("Tip: ")), input("Payment: "))
        bill_m.get(bid).show()

    elif choice == "0":
        print("Have a Good Day")
        break

