"""
=========================================
Task 4 - Calculate Total Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Calculate the total amount of all expenses.

Expected output:

Total Expense: Rp170000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
# import pandas as pd
# df = pd.DataFrame(expenses)
# print(f'Total Expense : IDR {df.amount.sum()}')

for cost in expenses:
    total = sum(cost['amount'] for cost in expenses)
print(f'Total Expense : Rp{total}')
