# Expense Tracker Application

## Overview
A complete Python desktop application for tracking personal expenses with data visualization capabilities. Built using Tkinter for the GUI, SQLite3 for local data storage, and Matplotlib for interactive charts.

**Status**: ✅ Fully Functional - Ready for use and demonstration

## Project Purpose
College-level GUI programming project demonstrating:
- Desktop application development with Python
- Database integration and CRUD operations
- Data visualization with embedded charts
- Professional UI/UX design patterns
- Production-ready code quality

## Recent Changes
**October 9, 2025**
- Initial project setup with Python 3.11
- Created modular database layer (database.py) with SQLite3
- Implemented main GUI application (expense_tracker.py) with Tkinter
- Added Matplotlib integration for summary visualizations
- Configured VNC workflow for desktop GUI display
- Added 20 sample expense records for demonstration
- Fixed database connection handling with proper try-finally blocks
- Ensured all database connections close properly to prevent resource leaks

## Project Architecture

### Core Components

**database.py** - Database Layer
- `ExpenseDatabase` class managing all SQLite operations
- CRUD operations: add_expense(), delete_expense(), get_all_expenses()
- Aggregation queries: get_expenses_by_category(), get_expenses_by_month(), get_total_expenses()
- Robust error handling with connection cleanup in finally blocks

**expense_tracker.py** - Main Application
- `ExpenseTrackerApp` class providing the Tkinter GUI
- Input form with validation for amount, category, and date
- Treeview table displaying expenses with alternating row colors
- Summary window with embedded Matplotlib charts (pie chart by category, bar chart by month)
- Modern ttk styling with responsive layout
- Real-time status bar showing total expenses

**add_sample_data.py** - Sample Data Generator
- Populates database with 20 demonstration expense records
- Covers multiple categories and date ranges (September-October 2025)
- Ready-to-use for testing and demonstration purposes

### Database Schema

**Table: expenses**
- `id` - INTEGER PRIMARY KEY AUTOINCREMENT
- `amount` - REAL NOT NULL
- `category` - TEXT NOT NULL
- `date` - TEXT NOT NULL (format: YYYY-MM-DD)

### Categories
Food, Transportation, Entertainment, Shopping, Bills, Healthcare, Education, Other

## Technical Stack
- **Language**: Python 3.11
- **GUI Framework**: Tkinter with ttk (themed widgets)
- **Database**: SQLite3 (local, file-based)
- **Visualization**: Matplotlib 3.10.7 with FigureCanvasTkAgg
- **Display**: VNC for desktop GUI in Replit environment

## Running the Application
1. Click the **Run** button in Replit
2. The application opens in the VNC viewer
3. Pre-loaded with sample data for immediate demonstration

### Manual Execution
```bash
python expense_tracker.py
```

### Reset Sample Data
```bash
python add_sample_data.py
```

## Key Features
- ✅ Add expenses with amount, category, and date
- ✅ Delete selected expenses with confirmation
- ✅ View all expenses in sortable table
- ✅ Visualize spending with pie chart (by category)
- ✅ Visualize spending with bar chart (by month)
- ✅ Real-time total expense tracking
- ✅ Modern, responsive UI with ttk styling
- ✅ Persistent data storage with SQLite

## File Structure
```
.
├── expense_tracker.py      # Main GUI application
├── database.py             # Database operations module
├── add_sample_data.py      # Sample data generator
├── expenses.db             # SQLite database (auto-created)
├── README.md              # User documentation
├── replit.md              # Project memory (this file)
└── .gitignore             # Python-specific ignores
```

## Development Notes

### Code Quality
- Modular, object-oriented design
- Comprehensive docstrings for all classes and methods
- Proper error handling with informative messages
- Resource cleanup with try-finally blocks
- Production-ready code suitable for college demonstration

### UI/UX Design
- Modern ttk styling with 'clam' theme
- Responsive grid layout with weight configuration
- Alternating row colors in expense table
- Clear visual hierarchy with labeled frames
- Intuitive button placement and icons

### Data Integrity
- Input validation for amount and date format
- Confirmation dialogs for destructive operations
- Automatic table refresh after modifications
- Safe SQL queries with parameterized statements

## Future Enhancements (Optional)
- Category filter dropdown to show expenses by specific category
- Total monthly expense summary label
- Expense editing functionality
- Date range filtering
- Export to CSV/Excel format
- Dark mode theme option

## Dependencies
All dependencies are managed via uv (Python package manager):
- matplotlib==3.10.7 (with NumPy, Pillow, etc.)
- tkinter (included with Python)
- sqlite3 (included with Python)

## Workflow Configuration
- **Name**: Expense Tracker
- **Command**: `python expense_tracker.py`
- **Output**: VNC (desktop GUI viewer)
- **Status**: Auto-starts on Replit run

## Notes for Demonstration
- Application launches immediately with sample data
- All features are functional and tested
- Clean, professional code suitable for code review
- Well-documented for educational purposes
- Demonstrates full-stack desktop app development skills
