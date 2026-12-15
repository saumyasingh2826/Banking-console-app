from transaction import Transaction
from transaction_type import TransactionType
import math

class Account:

    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance
        self.transactions = []

    # Deposit money
    def deposit(self, amount):

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Invalid deposit amount!")
            return

        if not math.isfinite(amount) or amount <= 0:
            print("Invalid deposit amount!")
            return

        new_balance = self.balance + amount

        if not math.isfinite(new_balance):
            print("Transaction exceeds supported balance!")
            return

        self.balance = new_balance

        self.transactions.append(
            Transaction(TransactionType.DEPOSIT, amount)
        )

        print("Money deposited successfully!")
        print(f"Updated Balance: Rs. {self.balance:.2f}")

    # Withdraw money
    def withdraw(self, amount):

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Invalid withdrawal amount!")
            return

        if not math.isfinite(amount) or amount <= 0:
            print("Invalid withdrawal amount!")
            return

        if amount > self.balance:
            print("Insufficient balance!")
            return

        self.balance -= amount

        self.transactions.append(
            Transaction(TransactionType.WITHDRAWAL, amount)
        )

        print("Money withdrawn successfully!")
        print(f"Updated Balance: Rs. {self.balance:.2f}")

    # Check balance
    def check_balance(self):

        print("\n========== ACCOUNT BALANCE ==========")
        print(f"Account Number: {self.account_number}")
        print(f"Account Holder: {self.name}")
        print(f"Available Balance: Rs. {self.balance:.2f}")
        print("=====================================")

    # Print transaction statement
    def print_statement(self):

        print("\n========== TRANSACTION STATEMENT ==========")
        print(f"Account Number: {self.account_number}")
        print(f"Account Holder: {self.name}")

        print("-------------------------------------------")
        print(f"{'TYPE':<12} | {'AMOUNT':<15} | DATE & TIME")
        print("-------------------------------------------")

        if not self.transactions:
            print("No transactions available.")

        else:
            for transaction in self.transactions:
                print(transaction)

        print("-------------------------------------------")
        print(f"Current Balance: Rs. {self.balance:.2f}")
        print("===========================================")