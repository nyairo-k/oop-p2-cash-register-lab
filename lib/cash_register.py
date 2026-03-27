#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    def add_item(self, item, price, quantity=1):
        self.total += price * quantity

        for _ in range(quantity):
            self.items.append(item)

        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
       if not self.previous_transactions or self.discount == 0:
         print("There is no discount to apply.")
         return

       discount_amount = self.total * (self.discount / 100)
       self.total -= discount_amount

       print(f"After the discount, the total comes to ${int(self.total)}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            return

        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]

        for _ in range(last["quantity"]):
            self.items.pop()