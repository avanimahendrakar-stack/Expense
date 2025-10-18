# 💰 Expense Tracker Application

A complete Python desktop application for tracking personal expenses with data visualization capabilities.

## 🎯 Features

- **Modern GUI Interface** - Built with Tkinter and ttk for a professional look
- **Expense Management** - Add, delete, and view expenses with ease
- **Category Tracking** - Organize expenses into 8 predefined categories
- **Data Visualization** - Interactive charts showing spending patterns
- **Local Database** - SQLite3 for reliable data storage
- **Responsive Design** - Fully resizable window with adaptive layout

## 📋 Requirements

- Python 3.11+
- Tkinter (included with Python)
- SQLite3 (included with Python)
- Matplotlib (for charts)

## 🚀 Getting Started

### Installation

All dependencies are already installed in this Replit environment.

### Repository

This project is mirrored on GitHub: [`avanimahendrakar-stack/Expense`](https://github.com/avanimahendrakar-stack/Expense)

### Running the Application

1. Click the **Run** button at the top of Replit
2. The Expense Tracker window will open in the VNC viewer
3. The application comes pre-loaded with sample data for demonstration

### Manual Run

You can also run the application manually:

```bash
python expense_tracker.py
```

## 📖 How to Use

### Adding an Expense

1. Enter the **Amount** in rupees (e.g., 45.99)
2. Select a **Category** from the dropdown menu
3. Edit the **Date** if needed (defaults to today, format: YYYY-MM-DD)
4. Click **➕ Add Expense** button

### Deleting an Expense

1. Select an expense from the table
2. Click **🗑️ Delete Selected** button
3. Confirm the deletion

### Viewing Summary

1. Click **📊 Show Summary** button
2. A new window will open showing:
   - **Pie Chart** - Total expenses by category
   - **Bar Chart** - Total expenses by month

### Categories Available

- Food
- Transportation
- Entertainment
- Shopping
- Bills
- Healthcare
- Education
- Other

## 📁 Project Structure

```
.
├── expense_tracker.py      # Main application file
├── database.py             # Database operations module
├── add_sample_data.py      # Script to add sample data
├── expenses.db             # SQLite database (auto-created)
└── README.md              # This file
```

## 🔧 Technical Details

### Database Schema

**Table: expenses**

| Column   | Type    | Description                    |
|----------|---------|--------------------------------|
| id       | INTEGER | Primary key (auto-increment)   |
| amount   | REAL    | Expense amount                 |
| category | TEXT    | Expense category               |
| date     | TEXT    | Date in YYYY-MM-DD format      |

### Key Components

- **ExpenseDatabase Class** - Handles all database operations
  - `add_expense()` - Insert new expense
  - `delete_expense()` - Remove expense by ID
  - `get_all_expenses()` - Retrieve all expenses
  - `get_expenses_by_category()` - Group by category for pie chart
  - `get_expenses_by_month()` - Group by month for bar chart

- **ExpenseTrackerApp Class** - Main GUI application
  - Input form with validation
  - Treeview table with alternating row colors
  - Matplotlib integration for charts
  - Responsive layout with ttk styling

## 🎨 UI Components

- **Input Section** - Amount entry, category dropdown, date picker
- **Action Buttons** - Add, Delete, Show Summary, Exit
- **Expense Table** - Displays all expenses with ID, Amount, Category, Date
- **Status Bar** - Shows total expenses in real-time
- **Summary Window** - Embedded Matplotlib charts

## 📊 Sample Data

The application comes with 20 pre-loaded sample expenses covering:
- Multiple categories
- September and October 2025 dates
- Various amounts for realistic visualization

To reset or add more sample data:
```bash
python add_sample_data.py
```

## 🎓 College Project Notes

This project demonstrates:
- **GUI Programming** - Professional Tkinter interface
- **Database Integration** - SQLite3 CRUD operations
- **Data Visualization** - Matplotlib charts embedded in Tkinter
- **Software Design** - Modular, object-oriented architecture
- **Code Quality** - Well-commented, production-ready code

## 🔒 Data Persistence

All expense data is stored in `expenses.db` and persists between sessions. The database is automatically created on first run.

## 🐛 Troubleshooting

**Issue**: Application doesn't start
- **Solution**: Ensure Python 3.11+ is installed and matplotlib is available

**Issue**: Charts don't display
- **Solution**: Verify matplotlib is installed: `pip show matplotlib`

**Issue**: Database error
- **Solution**: Delete `expenses.db` and restart the application to recreate it

## 📝 License

This project is created for educational purposes as a college-level GUI programming demonstration.

---

**Built with Python, Tkinter, SQLite3, and Matplotlib** ✨
