import math
from account import Account
from file_storage import FileStorage


FILE_PATH = "accounts.txt"


# Find account by account number
def get_account(accounts, account_number):

    for account in accounts:

        if account.account_number == account_number:
            return account

    return None


# Read valid menu choice
def read_int(message):

    while True:

        try:
            return int(input(message))

        except ValueError:
            print("Please enter a valid number!")


# Read amount
def read_amount(message):

    while True:

        try:
            return float(input(message))

        except ValueError:
            print("Please enter a valid amount!")


# Create new account
def create_account(accounts):

    print("\n========== CREATE ACCOUNT ==========")

    account_number = input("Enter account number: ").strip()

    if not account_number:
        print("Account number cannot be empty!")
        return

    if get_account(accounts, account_number) is not None:
        print("Account number already exists!")
        return

    name = input("Enter account holder name: ").strip()

    if not name or "," in name:
        print("Invalid account holder name!")
        return

    balance = read_amount("Enter opening balance: ")

    if not math.isfinite(balance) or balance < 0:
        print("Invalid opening balance!")
        return

    account = Account(account_number, name, balance)

    accounts.append(account)

    print("\nAccount created successfully!")
    print(f"Account Number: {account_number}")
    print(f"Account Holder: {name}")
    print(f"Opening Balance: Rs. {balance:.2f}")


# Find account
def find_account(accounts):

    account_number = input("Enter account number: ").strip()

    account = get_account(accounts, account_number)

    if account is None:
        print("Account not found!")

    return account


# Display all accounts
def display_accounts(accounts):

    print("\n========== ALL ACCOUNTS ==========")

    if not accounts:
        print("No accounts available.")
        return

    for account in accounts:

        print("----------------------------------")
        print(f"Account Number: {account.account_number}")
        print(f"Account Holder: {account.name}")
        print(f"Balance: Rs. {account.balance:.2f}")

    print("----------------------------------")


# Main application
def main():

    # Load accounts when application starts
    accounts = FileStorage.load_accounts(FILE_PATH)

    while True:

        print("\n")
        print("======================================")
        print("             BANKING SYSTEM")
        print("======================================")

        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Print Statement")
        print("6. Display All Accounts")
        print("7. Exit")

        print("======================================")

        choice = read_int("Enter your choice: ")

        if choice == 1:

            create_account(accounts)

        elif choice == 2:

            account = find_account(accounts)

            if account is not None:

                amount = read_amount("Enter deposit amount: ")

                account.deposit(amount)

        elif choice == 3:

            account = find_account(accounts)

            if account is not None:

                amount = read_amount("Enter withdrawal amount: ")

                account.withdraw(amount)

        elif choice == 4:

            account = find_account(accounts)

            if account is not None:
                account.check_balance()

        elif choice == 5:

            account = find_account(accounts)

            if account is not None:
                account.print_statement()

        elif choice == 6:

            display_accounts(accounts)

        elif choice == 7:

            FileStorage.save_accounts(accounts, FILE_PATH)

            print("\nThank you for using our bank!")
            print("Application closed.")

            break

        else:

            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()