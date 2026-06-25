"""billing.py - Bills"""
class Bill:
    def __init__(self, bill_id, order, tip, payment):
        self.bill_id = bill_id
        self.order = order
        self.tip = tip
        self.payment = payment
        self.total = order.total() + tip
    

    def show (self):
        self.order.show()
        print("  Tip: €" + str(self.tip))
        print ("  Total: €" + str(round(self.total, 2)) + " (" + self.payment.upper() + ")")


class BillManager:
    def __init__(self):
        self.bills = {}
        self.next_id = 1

    def create(self, order, tip, payment):
        bill = Bill(self.next_id, order, tip, payment)
        self.bills[self.next_id] = bill
        self.next_id += 1
        return bill.bill_id

    def get(self,bill_id):
        return self.bills.get(bill_id)  