"""
Banking CLI application
=======================
Implements the workflow from the flowchart:

    TOP LAYER     : Start program -> initialise Bank -> menu loop
    MIDDLE LAYER  : User choice -> input validation -> bank operations
    ERROR LAYER   : Custom exceptions raised by the domain layer and
                    caught by the CLI (try / except), which shows the
                    error and returns to the menu.

Structure of this file
----------------------
1. Custom exceptions
2. Account classes (Account, SavingsAccount, CurrentAccount)
3. Bank class (holds the accounts dictionary)
4. CLI helper functions (one per menu option)
5. main() - program entry point
"""

from datetime import datetime
from itertools import count


# =============================================================================
# 1. CUSTOM EXCEPTIONS
# =============================================================================
class BankError(Exception):
    """Base class for all banking errors (lets the CLI catch them together)."""


class InvalidAmountError(BankError):
    """Raised when an amount is zero or negative."""


class MinimumBalanceError(BankError):
    """Raised when a Savings account is opened below the minimum balance."""


class AccountNotFoundError(BankError):
    """Raised when an account number does not exist in the bank."""


class InsufficientFundsError(BankError):
    """Raised when a withdrawal exceeds balance (or overdraft limit)."""


# =============================================================================
# 2. ACCOUNT CLASSES
# =============================================================================
class Account:
    """Base account: holds common data and the deposit/withdraw logic."""

    def __init__(self, acc_num, holder_name, initial_deposit=0.0):
        self.acc_num = acc_num
        self.holder_name = holder_name
        self._balance = 0.0          # modified only through _update_balance()
        self.history = []            # list of transaction description strings
        self.account_type = "Account"

        # Record the opening deposit (if any) as the first history entry
        if initial_deposit > 0:
            self._update_balance(initial_deposit)
            self._log("Opening deposit", initial_deposit)

    # ---- read-only access to the balance -----------------------------------
    @property
    def balance(self):
        return self._balance

    # ---- internal helpers ----------------------------------------------------
    def _update_balance(self, delta):
        """Single place where the balance changes (the '_update_balance' box)."""
        self._balance += delta

    def _log(self, description, amount):
        """Append a timestamped entry to the transaction history."""
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"[{stamp}] {description}: {amount:.2f} "
                            f"(balance: {self._balance:.2f})")

    @staticmethod
    def _validate_amount(amount):
        """Decision: 'Is amount <= 0?' -> Yes: raise InvalidAmountError."""
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero.")

    def _check_funds(self, amount):
        """Overridden by subclasses to apply type-specific withdrawal rules."""
        raise NotImplementedError

    # ---- public operations ---------------------------------------------------
    def deposit(self, amount):
        self._validate_amount(amount)          # raises if amount <= 0
        self._update_balance(amount)
        self._log("Deposit", amount)

    def withdraw(self, amount):
        self._validate_amount(amount)          # raises if amount <= 0
        self._check_funds(amount)              # raises if insufficient funds
        self._update_balance(-amount)
        self._log("Withdrawal", amount)

    def can_withdraw(self, amount):
        """Validate a withdrawal WITHOUT changing anything (used by transfer)."""
        self._validate_amount(amount)
        self._check_funds(amount)

    def __str__(self):
        return (f"{self.account_type} | No: {self.acc_num} | "
                f"Holder: {self.holder_name} | Balance: {self._balance:.2f}")


class SavingsAccount(Account):
    """Savings: needs a minimum opening balance; may never go below zero."""

    MIN_BALANCE = 500.0

    def __init__(self, acc_num, holder_name, initial_deposit=0.0):
        # Decision: 'Savings < Min' -> raise MinimumBalanceError
        if initial_deposit < self.MIN_BALANCE:
            raise MinimumBalanceError(
                f"Savings account requires a minimum opening deposit "
                f"of {self.MIN_BALANCE:.2f}.")
        super().__init__(acc_num, holder_name, initial_deposit)
        self.account_type = "Savings"

    def _check_funds(self, amount):
        if self._balance - amount < 0:
            raise InsufficientFundsError(
                f"Insufficient funds. Available: {self._balance:.2f}")


class CurrentAccount(Account):
    """Current: may overdraw up to OVERDRAFT_LIMIT."""

    OVERDRAFT_LIMIT = 1000.0

    def __init__(self, acc_num, holder_name, initial_deposit=0.0):
        super().__init__(acc_num, holder_name, initial_deposit)
        self.account_type = "Current"

    def _check_funds(self, amount):
        if self._balance - amount < -self.OVERDRAFT_LIMIT:
            raise InsufficientFundsError(
                f"Overdraft limit of {self.OVERDRAFT_LIMIT:.2f} exceeded. "
                f"Balance: {self._balance:.2f}")


# =============================================================================
# 3. BANK CLASS
# =============================================================================
class Bank:
    """Holds all accounts in a dict {acc_num: Account_Obj}."""

    def __init__(self):
        self.accounts = {}                     # starts empty (flowchart: init)
        self._next_number = count(1001)        # auto-generated account numbers

    # ---- 'Call bank.create_account()' ----------------------------------------
    def create_account(self, name, initial_deposit, account_type):
        # Decision: 'Invalid initial deposit? (Deposit < 0 ...)'
        if initial_deposit < 0:
            raise InvalidAmountError("Initial deposit cannot be negative.")

        acc_num = next(self._next_number)

        # Instantiate Savings/Current account (Savings may raise MinimumBalanceError)
        if account_type == "savings":
            account = SavingsAccount(acc_num, name, initial_deposit)
        elif account_type == "current":
            account = CurrentAccount(acc_num, name, initial_deposit)
        else:
            raise BankError("Account type must be 'savings' or 'current'.")

        self.accounts[acc_num] = account       # save in Bank.accounts dict
        return account

    # ---- 'Call bank.get_account()' -------------------------------------------
    def get_account(self, acc_num):
        # Decision: 'Account exists?' -> No: raise AccountNotFoundError
        account = self.accounts.get(acc_num)
        if account is None:
            raise AccountNotFoundError(f"Account {acc_num} not found.")
        return account

    # ---- 'Call bank.transfer(source_num, target_num, amount)' ----------------
    def transfer(self, source_num, target_num, amount):
        # Verify account existence & balances (any failure raises an error)
        source = self.get_account(source_num)
        target = self.get_account(target_num)
        source.can_withdraw(amount)            # validates amount + funds

        # Invoke source.withdraw(amount) & target.deposit(amount)
        source.withdraw(amount)
        target.deposit(amount)


# =============================================================================
# 4. CLI HELPERS (one function per menu choice)
# =============================================================================
MENU = """
========== BANK MENU ==========
1. Open Account
2. Deposit
3. Withdraw
4. Transfer
5. View Details
q. Quit
==============================="""


def read_int(prompt):
    """Read an integer; a bad value raises BankError so the CLI can catch it."""
    try:
        return int(input(prompt).strip())
    except ValueError:
        raise BankError("Please enter a valid whole number.")


def read_amount(prompt):
    """Read a decimal amount; a bad value raises BankError."""
    try:
        return float(input(prompt).strip())
    except ValueError:
        raise BankError("Please enter a valid numeric amount.")


def open_account(bank):
    """Choice 1: prompt name, initial deposit, type -> bank.create_account()."""
    name = input("Account holder name: ").strip()
    if not name:
        raise BankError("Name cannot be empty.")
    deposit = read_amount("Initial deposit: ")
    acc_type = input("Account type (savings/current): ").strip().lower()

    account = bank.create_account(name, deposit, acc_type)
    print(f"Account created successfully!\n  {account}")


def deposit_or_withdraw(bank, choice):
    """Choices 2 & 3: share the same input flow, then call the right method."""
    acc_num = read_int("Account number: ")
    amount = read_amount("Amount: ")

    account = bank.get_account(acc_num)
    if choice == "2":
        account.deposit(amount)
        print(f"Deposit successful. New balance: {account.balance:.2f}")
    else:
        account.withdraw(amount)
        print(f"Withdrawal successful. New balance: {account.balance:.2f}")


def transfer(bank):
    """Choice 4: source, target, amount -> bank.transfer()."""
    source_num = read_int("Source account number: ")
    target_num = read_int("Target account number: ")
    amount = read_amount("Amount: ")

    bank.transfer(source_num, target_num, amount)
    print("Transfer successful.")


def view_details(bank):
    """Choice 5: show holder name, balance and history."""
    acc_num = read_int("Account number: ")
    account = bank.get_account(acc_num)

    print(f"\nHolder : {account.holder_name}")
    print(f"Type   : {account.account_type}")
    print(f"Balance: {account.balance:.2f}")
    print("History:")
    if account.history:
        for entry in account.history:
            print(f"  {entry}")
    else:
        print("  (no transactions yet)")


# =============================================================================
# 5. MAIN PROGRAM
# =============================================================================
def main():
    """Start Program (main): init Bank, then run the menu loop."""
    bank = Bank()                              # Initialize Bank instance

    while True:                                # While True: Display CLI Menu
        print(MENU)
        choice = input("Choose an option: ").strip().lower()

        # 'q. Quit' -> Display exit message -> End program
        if choice == "q":
            print("Thank you for banking with us. Goodbye!")
            break

        # try / except: any BankError is caught here, the error is shown
        # ("CLI catches & shows error") and control returns to the menu.
        try:
            if choice == "1":
                open_account(bank)
            elif choice in ("2", "3"):
                deposit_or_withdraw(bank, choice)
            elif choice == "4":
                transfer(bank)
            elif choice == "5":
                view_details(bank)
            else:
                print("Invalid choice. Please select from the menu.")
        except BankError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()