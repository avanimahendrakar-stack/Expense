"""
Database module for Expense Tracker Application
Handles SQLite3 database operations including table creation, 
CRUD operations, and data retrieval for expense records.
"""

import sqlite3
from datetime import datetime

class ExpenseDatabase:
    """Class to manage SQLite database operations for expense tracking"""
    
    def __init__(self, db_name="expenses.db"):
        """Initialize database connection and create table if not exists"""
        self.db_name = db_name
        self.create_table()
    
    def get_connection(self):
        """Establish and return a database connection"""
        return sqlite3.connect(self.db_name)
    
    def create_table(self):
        """Create expenses table if it doesn't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_expense(self, amount, category, date):
        """
        Add a new expense to the database
        
        Args:
            amount (float): Expense amount
            category (str): Expense category
            date (str): Date of expense in YYYY-MM-DD format
        
        Returns:
            bool: True if successful, False otherwise
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO expenses (amount, category, date)
                VALUES (?, ?, ?)
            ''', (amount, category, date))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding expense: {e}")
            return False
        finally:
            if conn:
                conn.close()
    
    def delete_expense(self, expense_id):
        """
        Delete an expense by ID
        
        Args:
            expense_id (int): ID of the expense to delete
        
        Returns:
            bool: True if successful, False otherwise
        """
        conn = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
            
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting expense: {e}")
            return False
        finally:
            if conn:
                conn.close()
    
    def get_all_expenses(self):
        """
        Retrieve all expenses from the database
        
        Returns:
            list: List of tuples containing expense records
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            
            cursor.execute('SELECT id, amount, category, date FROM expenses ORDER BY date DESC')
            expenses = cursor.fetchall()
            
            return expenses
        finally:
            conn.close()
    
    def get_expenses_by_category(self):
        """
        Get total expenses grouped by category
        
        Returns:
            dict: Dictionary with category as key and total amount as value
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT category, SUM(amount) as total
                FROM expenses
                GROUP BY category
            ''')
            
            results = cursor.fetchall()
            
            return {category: total for category, total in results}
        finally:
            conn.close()
    
    def get_expenses_by_month(self):
        """
        Get total expenses grouped by month
        
        Returns:
            dict: Dictionary with month as key and total amount as value
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT strftime('%Y-%m', date) as month, SUM(amount) as total
                FROM expenses
                GROUP BY month
                ORDER BY month
            ''')
            
            results = cursor.fetchall()
            
            return {month: total for month, total in results}
        finally:
            conn.close()
    
    def get_total_expenses(self):
        """
        Calculate total of all expenses
        
        Returns:
            float: Total sum of all expenses
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            
            cursor.execute('SELECT SUM(amount) FROM expenses')
            result = cursor.fetchone()[0]
            
            return result if result else 0.0
        finally:
            conn.close()
