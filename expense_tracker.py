"""
Expense Tracker Application
A complete GUI application for tracking personal expenses with 
data visualization capabilities using Tkinter, SQLite3, and Matplotlib.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from database import ExpenseDatabase

class ExpenseTrackerApp:
    """Main application class for the Expense Tracker"""
    
    def __init__(self, root):
        """Initialize the application"""
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("900x600")
        self.root.resizable(True, True)
        
        # Initialize database
        self.db = ExpenseDatabase()
        
        # Category options
        self.categories = [
            "Food",
            "Transportation",
            "Entertainment",
            "Shopping",
            "Bills",
            "Healthcare",
            "Education",
            "Other"
        ]
        
        # Configure styling
        self.setup_styles()
        
        # Create GUI components
        self.create_widgets()
        
        # Load initial data
        self.refresh_expense_list()
    
    def setup_styles(self):
        """Configure ttk styles for modern look"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors and fonts
        style.configure('Title.TLabel', font=('Helvetica', 16, 'bold'))
        style.configure('TButton', font=('Helvetica', 10))
        style.configure('TLabel', font=('Helvetica', 10))
        style.configure('TEntry', font=('Helvetica', 10))
        style.configure('Treeview', font=('Helvetica', 9), rowheight=25)
        style.configure('Treeview.Heading', font=('Helvetica', 10, 'bold'))
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for responsiveness
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="💰 Expense Tracker", style='Title.TLabel')
        title_label.grid(row=0, column=0, pady=(0, 20), sticky=tk.W)
        
        # Input Frame
        self.create_input_frame(main_frame)
        
        # Table Frame
        self.create_table_frame(main_frame)
        
        # Button Frame
        self.create_button_frame(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
    
    def create_input_frame(self, parent):
        """Create input form for adding expenses"""
        input_frame = ttk.LabelFrame(parent, text="Add New Expense", padding="10")
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(1, weight=1)
        input_frame.columnconfigure(3, weight=1)
        input_frame.columnconfigure(5, weight=1)
        
        # Amount field
        ttk.Label(input_frame, text="Amount (₹):").grid(row=0, column=0, padx=(0, 5), sticky=tk.W)
        self.amount_var = tk.StringVar()
        amount_entry = ttk.Entry(input_frame, textvariable=self.amount_var, width=15)
        amount_entry.grid(row=0, column=1, padx=(0, 20), sticky=(tk.W, tk.E))
        
        # Category dropdown
        ttk.Label(input_frame, text="Category:").grid(row=0, column=2, padx=(0, 5), sticky=tk.W)
        self.category_var = tk.StringVar()
        category_combo = ttk.Combobox(input_frame, textvariable=self.category_var, 
                                      values=self.categories, state='readonly', width=15)
        category_combo.grid(row=0, column=3, padx=(0, 20), sticky=(tk.W, tk.E))
        category_combo.current(0)
        
        # Date field (auto-filled with today's date)
        ttk.Label(input_frame, text="Date:").grid(row=0, column=4, padx=(0, 5), sticky=tk.W)
        self.date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        date_entry = ttk.Entry(input_frame, textvariable=self.date_var, width=15)
        date_entry.grid(row=0, column=5, sticky=(tk.W, tk.E))
        
        # Add button in the input frame
        add_btn = ttk.Button(input_frame, text="➕ Add Expense", command=self.add_expense)
        add_btn.grid(row=0, column=6, padx=(20, 0))
    
    def create_table_frame(self, parent):
        """Create table to display expenses"""
        table_frame = ttk.LabelFrame(parent, text="Expense History", padding="10")
        table_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        # Create Treeview with scrollbar
        tree_scroll = ttk.Scrollbar(table_frame)
        tree_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.expense_tree = ttk.Treeview(table_frame, 
                                         columns=('ID', 'Amount', 'Category', 'Date'),
                                         show='headings',
                                         yscrollcommand=tree_scroll.set)
        
        tree_scroll.config(command=self.expense_tree.yview)
        
        # Define column headings
        self.expense_tree.heading('ID', text='ID')
        self.expense_tree.heading('Amount', text='Amount (₹)')
        self.expense_tree.heading('Category', text='Category')
        self.expense_tree.heading('Date', text='Date')
        
        # Define column widths
        self.expense_tree.column('ID', width=50, anchor=tk.CENTER)
        self.expense_tree.column('Amount', width=120, anchor=tk.E)
        self.expense_tree.column('Category', width=150, anchor=tk.W)
        self.expense_tree.column('Date', width=120, anchor=tk.CENTER)
        
        self.expense_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Alternating row colors
        self.expense_tree.tag_configure('oddrow', background='#f0f0f0')
        self.expense_tree.tag_configure('evenrow', background='white')
    
    def create_button_frame(self, parent):
        """Create button frame for actions"""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Delete button
        delete_btn = ttk.Button(button_frame, text="🗑️ Delete Selected", command=self.delete_expense)
        delete_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Summary button
        summary_btn = ttk.Button(button_frame, text="📊 Show Summary", command=self.show_summary)
        summary_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Exit button
        exit_btn = ttk.Button(button_frame, text="❌ Exit", command=self.root.quit)
        exit_btn.grid(row=0, column=2)
    
    def create_status_bar(self, parent):
        """Create status bar showing total expenses"""
        self.status_frame = ttk.Frame(parent, relief=tk.SUNKEN)
        self.status_frame.grid(row=4, column=0, sticky=(tk.W, tk.E))
        
        self.status_label = ttk.Label(self.status_frame, text="Total Expenses: ₹0.00")
        self.status_label.grid(row=0, column=0, padx=5, pady=2)
    
    def add_expense(self):
        """Add a new expense to the database"""
        try:
            # Validate amount
            amount = float(self.amount_var.get())
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than 0")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid amount")
            return
        
        # Get category and date
        category = self.category_var.get()
        date = self.date_var.get()
        
        # Validate date format
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD")
            return
        
        # Add to database
        if self.db.add_expense(amount, category, date):
            messagebox.showinfo("Success", "Expense added successfully!")
            
            # Clear input fields
            self.amount_var.set("")
            self.category_var.set(self.categories[0])
            self.date_var.set(datetime.now().strftime("%Y-%m-%d"))
            
            # Refresh display
            self.refresh_expense_list()
        else:
            messagebox.showerror("Error", "Failed to add expense")
    
    def delete_expense(self):
        """Delete selected expense from database"""
        selected = self.expense_tree.selection()
        
        if not selected:
            messagebox.showwarning("Warning", "Please select an expense to delete")
            return
        
        # Get the expense ID from the selected row
        item = self.expense_tree.item(selected[0])
        expense_id = item['values'][0]
        
        # Confirm deletion
        confirm = messagebox.askyesno("Confirm Delete", 
                                      f"Are you sure you want to delete expense ID {expense_id}?")
        
        if confirm:
            if self.db.delete_expense(expense_id):
                messagebox.showinfo("Success", "Expense deleted successfully!")
                self.refresh_expense_list()
            else:
                messagebox.showerror("Error", "Failed to delete expense")
    
    def refresh_expense_list(self):
        """Refresh the expense list from database"""
        # Clear existing items
        for item in self.expense_tree.get_children():
            self.expense_tree.delete(item)
        
        # Get all expenses
        expenses = self.db.get_all_expenses()
        
        # Insert into tree with alternating colors
        for idx, expense in enumerate(expenses):
            tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
            self.expense_tree.insert('', tk.END, values=expense, tags=(tag,))
        
        # Update total in status bar
        total = self.db.get_total_expenses()
        self.status_label.config(text=f"Total Expenses: ₹{total:.2f}")
    
    def show_summary(self):
        """Show summary window with charts"""
        # Check if there's data to display
        if self.db.get_total_expenses() == 0:
            messagebox.showinfo("No Data", "No expenses to display. Add some expenses first!")
            return
        
        # Create new window
        summary_window = tk.Toplevel(self.root)
        summary_window.title("Expense Summary")
        summary_window.geometry("1000x600")
        
        # Create figure with subplots
        fig = Figure(figsize=(10, 5), dpi=100)
        
        # Pie chart - Expenses by Category
        ax1 = fig.add_subplot(121)
        category_data = self.db.get_expenses_by_category()
        
        if category_data:
            categories = list(category_data.keys())
            amounts = list(category_data.values())
            
            colors = plt.cm.Set3.colors
            ax1.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=90, colors=colors)
            ax1.set_title('Expenses by Category', fontsize=14, fontweight='bold')
        
        # Bar chart - Expenses by Month
        ax2 = fig.add_subplot(122)
        month_data = self.db.get_expenses_by_month()
        
        if month_data:
            months = list(month_data.keys())
            amounts = list(month_data.values())
            
            ax2.bar(months, amounts, color='steelblue', alpha=0.7)
            ax2.set_title('Expenses by Month', fontsize=14, fontweight='bold')
            ax2.set_xlabel('Month', fontweight='bold')
            ax2.set_ylabel('Amount (₹)', fontweight='bold')
            ax2.tick_params(axis='x', rotation=45)
            
            # Add value labels on bars
            for i, (month, amount) in enumerate(zip(months, amounts)):
                ax2.text(i, amount, f'₹{amount:.0f}', ha='center', va='bottom')
        
        fig.tight_layout()
        
        # Embed in Tkinter window
        canvas = FigureCanvasTkAgg(fig, master=summary_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Close button
        close_btn = ttk.Button(summary_window, text="Close", command=summary_window.destroy)
        close_btn.pack(pady=10)


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
