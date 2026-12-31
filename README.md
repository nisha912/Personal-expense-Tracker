Personal Expense Tracker with CSV

1. Project Description

Personal Expense Tracker is a Python-based application used to record, manage and track daily expenses. It helps users maintain their expense details easily using a CSV file.

2. Objectives

- To record daily expenses.
- To manage expense details.
- To calculate total expenses.
- To track expenses by category and month.

3. Features

- Add new expenses.
- View all expenses.
- Filter expenses by category.
- Filter expenses by month.
- Calculate category-wise expenses.
- Display the grand total.
- Find the biggest expense.
- Store expense details permanently in a CSV file.

4. Technologies Used

- Python
- CSV Module
- VS Code

5. Python Concepts Used

- Functions
- Lists
- Dictionaries
- File Handling
- CSV Module
- Exception Handling
- Date Validation

6. CSV File Format

The expenses.csv file stores expense details using the following columns:

- Date
- Category
- Description
- Amount

Example:

Date| Category| Description| Amount
2026-12-31| Food| Lunch| 150
2026-12-30| Travel| Bus Ticket| 50
2026-12-29| Shopping| Notebook| 100

7. How to Run the Project

1. Open the project folder in VS Code.
2. Open the Terminal.
3. Run the following command:

"py expense_tracker.py"

4. Select an option from the menu.
5. Enter the required expense details.

8. Menu Options

1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Quit

9. Problem Faced and Solution

While calculating the expense summary, a ValueError occurred because two expense records were joined in a single CSV line.

I fixed this problem by correcting the CSV file format and placing each expense record on a separate line.

10. Conclusion

The Personal Expense Tracker project helps users record, manage and track their daily expenses easily. It also improves understanding of Python programming and CSV file handling.