"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below
print("Please enter 5 expenses")
expenses = []
for i in range(1,6,1):
    print(f"Expense {i}:")
    category = str(input("Category: ")).lower()
    amount = int(input("Amount: "))
    expense = {
        "category": category,
        "amount": amount
    }
    expenses.append(expense)

import pandas as pd
df = pd.DataFrame(expenses)
df.sort_values(by='amount',ascending=False)
