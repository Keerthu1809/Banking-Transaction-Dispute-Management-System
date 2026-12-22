from services.transaction_service import view_transactions

transactions = view_transactions()

print("Total Transactions:", len(transactions))

for transaction in transactions:
    print(transaction)