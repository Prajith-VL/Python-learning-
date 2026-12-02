# 🏦 CLI Bank Management System

A command-line banking application built in Python to demonstrate **Object-Oriented Programming (OOP)** principles, **custom exception hierarchies**, and **layered software architecture** using only the Python standard library.

---

## 📋 Table of Contents
- [Overview](#overview)
- [Architecture & Design Patterns](#architecture--design-patterns)
- [Program Flow](#program-flow)
- [Features](#features)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Usage Example](#usage-example)
- [Future Improvements](#future-improvements)

---

## 🔍 Overview

This project models core retail banking operations—account creation, deposits, withdrawals, atomic inter-account transfers, and transaction auditing—while enforcing strict separation between **business domain logic** and **CLI presentation**.

Instead of relying on procedural scripts or raw dictionaries, every bank entity is encapsulated within dedicated classes that protect internal state and enforce domain invariants through custom exceptions.

---

## 🏛️ Architecture & Design Patterns

The codebase is organized into three decoupled layers:

1. **Domain & Account Layer (`Account`, `SavingsAccount`, `CurrentAccount`)**
   - **Encapsulation:** Account balances are stored as protected attributes (`_balance`) exposed via a read-only `@property` getter, preventing arbitrary external mutation while routing all balance changes through `_update_balance()`.
   - **Inheritance & Polymorphism (Template Method Pattern):** The base `Account` class defines the shared `withdraw()` workflow and delegates balance rule enforcement to `_check_funds()`, which is overridden by subclasses:
     - `SavingsAccount`: Enforces a minimum opening deposit (`₹500.00`) and prohibits negative balances.
     - `CurrentAccount`: Permits overdrafts up to a configurable limit (`₹1,000.00`).
2. **Manager Layer (`Bank`)**
   - Stores active accounts in an in-memory hash map (`{acc_num: Account}`) for $O(1)$ account lookups.
   - Coordinates multi-step operations such as `transfer()`, validating pre-conditions via `can_withdraw()` before mutating source or target balances.
3. **Custom Exception Hierarchy (`BankError`)**
   - Implements the **"Raise Low, Catch High"** principle: domain methods never print error messages directly; instead, they raise semantic exceptions (`InvalidAmountError`, `MinimumBalanceError`, `AccountNotFoundError`, `InsufficientFundsError`) that bubble up to a single `try / except BankError` boundary in `main()`.

---

## 🔄 Program Flow

> *Tip: Save your generated architecture diagram as `assets/flowchart.png` in your repo to display it here.*

```text
TOP LAYER     : Start Program (main) ──▶ Initialize Bank ({acc_num: Account}) ──▶ Menu Loop
MIDDLE LAYER  : User Choice ──▶ Input Parsing ──▶ Bank / Account Domain Methods
ERROR LAYER   : Domain raises BankError subclass ──▶ CLI catches & displays message ──▶ Loop continues
✨ Features
Account Onboarding: Open Savings or Current accounts with auto-incrementing account numbers (1001+) and opening deposit validation.

Deposits & Withdrawals: Real-time input validation and type-specific balance/overdraft rule checks.

Inter-Account Transfers: Pre-validated fund transfers between accounts with unified transaction logging.

Audit Trail: Timestamped transaction history (YYYY-MM-DD HH:MM:SS) automatically recorded for every balance mutation.

Zero External Dependencies: Built 100% with Python's built-in standard library (datetime, itertools).

📁 Project Structure
Plaintext
bank-management-system/
├── assets/
│   └── flowchart.png       # Program execution & exception flow diagram
├── bank_system.py          # Core domain models, custom exceptions, and CLI loop
└── README.md               # Project documentation
🚀 Getting Started
Prerequisites
Python 3.8+ installed on your machine.

Installation & Execution
Clone the repository:

Bash
git clone [https://github.com/](https://github.com/)<your-username>/bank-management-system.git
cd bank-management-system
Run the application:

Bash
python bank_system.py
💻 Usage Example
Plaintext
========== BANK MENU ==========
1. Open Account
2. Deposit
3. Withdraw
4. Transfer
5. View Details
q. Quit
===============================
Choose an option: 1
Account holder name: Prajith
Initial deposit: 1000
Account type (savings/current): savings
Account created successfully!
  Savings | No: 1001 | Holder: Prajith | Balance: 1000.00

Choose an option: 3
Account number: 1001
Amount: 1500
Error: Insufficient funds. Available: 1000.00
🛠️ Future Improvements
[ ] JSON Persistence (to_dict / from_dict): Serialize account state and transaction logs to disk so data persists across sessions.

[ ] Self-Transfer Guard: Explicitly reject transfers where source_num == target_num.

[ ] Unit Testing (pytest): Add automated test suites covering boundary conditions (overdraft limits, minimum balance violations, and invalid inputs).