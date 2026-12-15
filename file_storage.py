import os
import math
from account import Account


class FileStorage:

    # Save accounts into file
    @staticmethod
    def save_accounts(accounts, path):

        try:
            with open(path, "w", encoding="utf-8") as file:

                for account in accounts:

                    file.write(
                        f"{account.account_number},"
                        f"{account.name},"
                        f"{account.balance}\n"
                    )

            print("Accounts saved successfully!")

        except OSError as error:
            print(f"Error saving accounts: {error}")

    # Load accounts from file
    @staticmethod
    def load_accounts(path):

        accounts = []

        if not os.path.exists(path):
            print("No existing account file found.")
            print("Starting with zero accounts.")
            return accounts

        try:
            account_numbers = set()

            with open(path, "r", encoding="utf-8") as file:

                for line in file:

                    line = line.strip()

                    if not line:
                        raise ValueError("Empty account record found.")

                    data = line.split(",")

                    if len(data) != 3:
                        raise ValueError("Invalid account record.")

                    account_number = data[0].strip()
                    name = data[1].strip()

                    if not account_number or not name:
                        raise ValueError("Invalid account details.")

                    if account_number in account_numbers:
                        raise ValueError("Duplicate account number.")

                    balance = float(data[2].strip())

                    if not math.isfinite(balance) or balance < 0:
                        raise ValueError("Invalid account balance.")

                    account_numbers.add(account_number)

                    account = Account(
                        account_number,
                        name,
                        balance
                    )

                    accounts.append(account)

            print("Accounts loaded successfully!")
            print(f"Total Accounts: {len(accounts)}")

        except (OSError, ValueError, UnicodeError) as error:

            print(f"Error reading account file: {error}")
            print("Starting with zero accounts.")

            accounts.clear()

        return accounts