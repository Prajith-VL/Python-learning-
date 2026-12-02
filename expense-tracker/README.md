# 💸 CLI Expense Tracker

A lightweight command-line expense tracking application built in Python to master **data modeling with dictionaries and lists**, **JSON file persistence**, and **clean separation of concerns** using only the Python standard library.

---

## 📋 Table of Contents
- [Overview](#overview)
- [Architecture & Data Model](#architecture--data-model)
- [Program Flow](#program-flow)
- [Features](#features)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Usage Example](#usage-example)
- [Future Improvements](#future-improvements)

---

## 🔍 Overview

This project solves the core problem of **in-memory vs. persistent storage**: Python data structures live temporarily in RAM, while expense records must survive across sessions on disk. 

The application separates **disk serialization** (`json`), **in-memory business logic** (CRUD operations and dictionary aggregation), and the **interactive CLI loop**, ensuring data is safely synchronized to `expenses.json` after every mutation.

---

## 🏛️ Architecture & Data Model

### 1. In-Memory Data Structure (`list` of `dict`s)
Expenses are stored in memory as an ordered `list` of uniform `dict` records—preserving entry order and allowing duplicate items on the same day while giving each entry named fields and a unique primary key:

```json
[
    {
        "id": 1,
        "item": "Coffee",
        "category": "food",
        "amount": 120.0,
        "date": "29-11-2026"
    }
]
2. Layered Design
File Handling Layer (load_expenses, save_expenses)

Uses Python's with open(..., encoding="utf-8") context manager to guarantee safe file closure.

Gracefully handles first-time runs (os.path.exists) and empty or corrupted files (json.JSONDecodeError) by falling back to an empty list [].

Core Logic Layer (add_expense, view_expenses, delete_expense, get_category_totals)

Collision-Free ID Generation: Computes max(exp["id"] for exp in expenses) + 1 dynamically so deleting earlier records never causes ID collisions.

Dictionary Aggregation: Builds an on-the-fly summary dictionary ({category: total}) using .get(category, 0.0) to avoid KeyError exceptions.

CLI Interface Layer (main)

Guards numeric inputs (float for amounts, int for IDs) with try / except ValueError blocks and routes menu choices cleanly.

🔄 Program Flow
Tip: Save your generated flowchart image as assets/flowchart.png in your repo to display it here.

Plaintext
STARTUP   : main() ──▶ load_expenses() ──▶ Read expenses.json into list of dicts
EVENT LOOP: Display Menu (1-4, q) ──▶ Execute CRUD / Aggregation ──▶ Sync changes to disk
EXIT      : Choice 'q' ──▶ Terminate loop cleanly
✨ Features
Add Expenses: Record item name, normalized lowercase category, decimal amount, and date with automatic unique ID assignment.

View All Expenses: Displays a formatted ledger of all recorded transactions from disk.

Delete by ID: Removes specific entries by their unique "id" key and immediately updates expenses.json.

Category Summary: Dynamically aggregates total spending grouped by category.

Fault-Tolerant Persistence: Automatically creates expenses.json on first write and safely handles missing or empty JSON files.

📁 Project Structure
Plaintext
expense-tracker/
├── assets/
│   └── flowchart.png       # Program execution & file I/O flow diagram
├── tracker.py              # File handling, CRUD logic, and CLI entry point
├── expenses.json           # Auto-generated local JSON data store
└── README.md               # Project documentation
🚀 Getting Started
Prerequisites
Python 3.8+ installed on your machine.

Installation & Execution
Clone the repository:

Bash
git clone [https://github.com/](https://github.com/)<your-username>/expense-tracker.git
cd expense-tracker
Run the application:

Bash
python tracker.py
💻 Usage Example
Plaintext
Welcome to the Expense Tracker!

Choose an option:
1. Add Expense
2. View All Expenses
3. Delete Expense by ID
4. Category Summary
q. Quit
Enter choice: 1
Enter expense item: Masala Dosa
Enter category: Food
Enter amount: 85.50
Enter date (DD-MM-YYYY): 02-12-2026
Added 'Masala Dosa' (ID: 1) successfully.

Choose an option: 4

--- Category Totals ---
Food: ₹85.50
🛠️ Future Improvements
[ ] Date & Category Filtering: Filter expenses by specific date ranges or individual categories.

[ ] Edit Existing Entries: Update the amount, category, or item name of an existing record by ID.

[ ] CSV Export: Add an option to export expenses.json into a .csv report for spreadsheet analysis.