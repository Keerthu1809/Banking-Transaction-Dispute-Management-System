
class Transaction:

    def __init__(self, transaction_id, reference_number, amount, transaction_type, status):
        self.transaction_id = transaction_id
        self.reference_number = reference_number
        self.amount = amount
        self.transaction_type = transaction_type
        self.status = status

    def display_details(self):
        print("Transaction ID:", self.transaction_id)
        print("Reference Number:", self.reference_number)
        print("Amount:", self.amount)
        print("Transaction Type:", self.transaction_type)
        print("Status:", self.status)


transaction1 = Transaction(
    101,
    "REF1001",
    5000,
    "Credit",
    "Success"
)

transaction1.display_details()