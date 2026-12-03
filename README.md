Expense Tracker

A command-line expense tracking application built with Python using Object-Oriented Programming (OOP).

Features

Add, edit and delete expenses

View all expenses

Calculate total expenses

View spending statistics by category

Search expenses by name or category

Filter expenses by date range

Save and load expenses using JSON

Create and restore backup files

Export expenses to CSV

Input validation and error handling

Automated unit tests using unittest

Technologies

Python

Object-Oriented Programming (OOP)

JSON

CSV

unittest

Git and GitHub

Project Structure

expense-tracker/
│
├── main.py
├── models.py
├── storage_oop.py
├── export_oop.py
│
├── test_models.py
├── test_storage.py
├── test_export.py
├── test_unittest.py
│
├── .gitignore
└── README.md

Installation and Setup

Clone the repository:

git clone https://github.com/emelinmatvej38-afk/expense-tracker.git

Navigate to the project directory:

cd expense-tracker

Run the application:

python main.py

Running Tests

Run all tests with:

python -m unittest discover -s . -p "test_*.py" -v

The project includes automated tests for expense management, data storage, CSV export and other functionality.

Current test result: 19 tests passed.

Data Storage

Expenses are stored locally in JSON format.

The application also supports:

Creating backup files

Restoring data from backups

Exporting expense records to CSV

Author

Metthew Emelin

GitHub: @emelinmatvej38-afk

This project was developed as part of my Python programming learning journey and portfolio.