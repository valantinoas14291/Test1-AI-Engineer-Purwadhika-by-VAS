"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below
def show_expenses(data):
    for i, cost in enumerate(expenses, start=1):
        print(f"{i}    {cost['category']}       {cost['amount']}")

def calculate_total(data):
    for cost in expenses:
        total = sum(cost['amount'] for cost in expenses)
    return total

def max_expenses(data):
    for i in expenses:
        if i['amount'] == max(cost['amount'] for cost in expenses):
            return i['category'], i['amount']


show_expenses(expenses)

print(f"Total Expense : Rp{calculate_total(expenses)}")

max_category, max_amount = max_expenses(expenses)
print(f"Highest Expense : {max_category} with Rp{max_amount}")
