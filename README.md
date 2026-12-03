# Expense Tracker

A command-line expense tracking application built with Python using Object-Oriented Programming (OOP).

## Features

- Add, edit, and delete expenses
- View all expenses
- Calculate total expenses
- View spending statistics by category
- Search expenses by name or category
- Filter expenses by date range
- Save and load expenses using JSON
- Create and restore backup files
- Export expenses to CSV
- Input validation and error handling
- Automated unit testing with `unittest`

## Technologies

- Python
- Object-Oriented Programming (OOP)
- JSON
- CSV
- unittest
- Git and GitHub

## Project Structure

```text
expense-tracker/
│
├── tests/
│   ├── test_models.py
│   ├── test_storage.py
│   ├── test_export.py
│   └── test_unittest.py
│
├── main.py
├── models.py
├── storage_oop.py
├── export_oop.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/emelinmatvej38-afk/expense-tracker.git
```

Navigate to the project directory:

```bash
cd expense-tracker
```

Run the application:

```bash
python main.py
```

## Running Tests

Run all tests with:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The project includes automated tests for:

- Expense management
- Data storage and backup functionality
- CSV export
- Input validation and calculations

**Current test result: 19 tests passed.**

## Data Storage

Expenses are stored locally in JSON format.

The application also supports:

- Creating backup files
- Restoring data from backups
- Exporting expense records to CSV

## Author

**Metthew Emelin**

GitHub: [@emelinmatvej38-afk](https://github.com/emelinmatvej38-afk)

This project was developed as part of my Python programming learning journey and portfolio.
