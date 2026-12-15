from datetime import datetime
from transaction_type import TransactionType


class Transaction:

    def __init__(self, transaction_type, amount):
        self.type = transaction_type
        self.amount = amount
        self.timestamp = datetime.now()

    def __str__(self):
        return (
            f"{self.type.value:<12} | "
            f"Rs. {self.amount:<12.2f} | "
            f"{self.timestamp.strftime('%d-%m-%Y %H:%M:%S')}"
        )