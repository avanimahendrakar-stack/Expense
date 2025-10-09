"""
Sample Data Script
Adds demonstration expense data to the database for testing purposes
"""

from database import ExpenseDatabase
from datetime import datetime, timedelta
import random

def add_sample_expenses():
    """Add sample expenses to demonstrate the application"""
    db = ExpenseDatabase()
    
    # Sample expense data
    sample_expenses = [
        (45.99, "Food", "2025-10-01"),
        (120.00, "Bills", "2025-10-01"),
        (25.50, "Transportation", "2025-10-02"),
        (89.99, "Shopping", "2025-10-03"),
        (35.00, "Food", "2025-10-04"),
        (15.00, "Transportation", "2025-10-05"),
        (200.00, "Entertainment", "2025-10-05"),
        (55.00, "Food", "2025-10-06"),
        (75.00, "Healthcare", "2025-10-07"),
        (18.50, "Transportation", "2025-10-08"),
        (150.00, "Education", "2025-10-08"),
        (42.00, "Food", "2025-10-09"),
        (95.00, "Shopping", "2025-10-09"),
        (30.00, "Entertainment", "2025-09-28"),
        (85.00, "Bills", "2025-09-25"),
        (60.00, "Food", "2025-09-20"),
        (28.00, "Transportation", "2025-09-18"),
        (110.00, "Shopping", "2025-09-15"),
        (45.00, "Entertainment", "2025-09-10"),
        (180.00, "Bills", "2025-09-01"),
    ]
    
    # Add each sample expense
    for amount, category, date in sample_expenses:
        db.add_expense(amount, category, date)
    
    print(f"Successfully added {len(sample_expenses)} sample expenses!")
    print("\nSample data includes:")
    print("- Expenses from September and October 2025")
    print("- Multiple categories: Food, Bills, Transportation, Shopping, etc.")
    print("- Ready for visualization in charts")
    print("\nYou can now run the Expense Tracker application!")

if __name__ == "__main__":
    add_sample_expenses()
