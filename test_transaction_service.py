
from models.transaction import Transaction

from services.transaction_service import (
    add_transaction,
    view_transactions,
    search_transaction,
    update_transaction,
    delete_transaction
)

# Add transaction
t1 = Transaction(101, "REF1001", 5000, "Credit", "Success")

add_transaction(t1)

print("\n--- All Transactions ---")
view_transactions()

print("\n--- Search Transaction ---")
search_transaction(101)

print("\n--- Update Transaction ---")
update_transaction(101, "Pending")

print("\n--- Delete Transaction ---")
delete_transaction(101)

print("\n--- Final Transaction List ---")
view_transactions()
