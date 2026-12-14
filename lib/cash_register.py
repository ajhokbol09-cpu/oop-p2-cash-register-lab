#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self.total = 0.0
    self.items = []
    self.previous_transactions = []
    self._transaction_totals = []
    self._discount_applied = False
    self._discount = 0
    self.discount = discount

  # Validate discount as an integer from 0 to 100.
  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    if type(value) is int and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  # Add an item and record the transaction.
  def add_item(self, item, price, quantity=1):
    transaction_total = price * quantity
    self.total += transaction_total
    self._transaction_totals.append(transaction_total)

    for _ in range(quantity):
      self.items.append(item)

    self.previous_transactions.append({
      "item": item,
      "price": price,
      "quantity": quantity
    })

  # Apply the percentage discount to the total.
  def apply_discount(self):
    if self.discount == 0:
      print("There is no discount to apply.")
    else:
      discount_factor = 1 - self.discount / 100
      self._transaction_totals = [
        transaction_total * discount_factor
        for transaction_total in self._transaction_totals
      ]
      self.total = round(
        self.total * discount_factor, 2
      )
      self._discount_applied = True
      print(
        f"After the discount, the total comes to ${self.total:g}."
      )

  # Void the most recent transaction.
  def void_last_transaction(self):
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    transaction = self.previous_transactions.pop()
    transaction_total = self._transaction_totals.pop()

    if self._discount_applied:
      self.total = round(sum(self._transaction_totals), 2)
    else:
      self.total = round(
        self.total - transaction_total, 2
      )

    for _ in range(transaction["quantity"]):
      self.items.remove(transaction["item"])
