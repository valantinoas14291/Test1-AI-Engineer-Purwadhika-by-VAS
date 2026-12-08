"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below
print("Masukan total data yang diinginkan")
n = int(input())

for i in range(n):
    print("Masukan kategori pengeluaran")
    category = str(input()).lower()

    if category in ["food and beverage", "transportation", "payment and installation", "entertainment", "others"]:
        print("Category Accepted.")
    else:
        print("Invalid Category!")


