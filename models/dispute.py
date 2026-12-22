
class Dispute:

    def __init__(self, dispute_id, transaction_id, reason, status):
        self.dispute_id = dispute_id
        self.transaction_id = transaction_id
        self.reason = reason
        self.status = status

    def display_details(self):
        print("Dispute ID:", self.dispute_id)
        print("Transaction ID:", self.transaction_id)
        print("Reason:", self.reason)
        print("Status:", self.status)


# Create a Dispute object
dispute1 = Dispute(
    201,
    101,
    "Amount debited but not credited",
    "Open"
)

dispute1.display_details()
