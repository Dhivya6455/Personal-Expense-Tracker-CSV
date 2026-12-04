# Personal Expense Tracker with CSV

## Project Description
The Personal Expense Tracker is a Python-based application that helps users record and manage their daily expenses.

It allows users to add expenses, view all expenses, filter expenses by category or month, and generate expense summaries. All expense records are stored in a CSV file so that the data remains available even after closing the program.

## Features
- Add new expenses.
- View all recorded expenses.
- Filter expenses by category.
- Filter expenses by month.
- Validate dates and expense amounts.
- Store expense records in a CSV file.
- Display category-wise expense totals.
- Calculate the grand total.
- Identify the biggest single expense.

## Technologies Used
- Python 3
- CSV Module
- Datetime Module
- Collections Module

## Project Menu
1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Quit

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

## CSV File Format

Expenses are stored in `expenses.csv`.

Example:

```csv
date,category,description,amount
2026-12-06,Food,Lunch,105.00
2026-12-07,Travel,Bus Ticket,50.00
2026-12-08,Study,Notebook,80.00
```

## Project Structure

```text
Personal-Expense-Tracker-CSV/
│
├── main.py
├── expenses.csv
└── README.md
```

## Learning Outcomes
- Python file handling.
- Reading and writing CSV files.
- Date and amount validation.
- Using dictionaries and functions.
- Calculating category-wise totals.
- Creating menu-driven applications.

