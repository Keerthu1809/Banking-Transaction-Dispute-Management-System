
from services.validation_service import (
    validate_amount,
    validate_transaction_type,
    validate_transaction_status
)

print("Amount validation:", validate_amount(5000))

print("Transaction type validation:", validate_transaction_type("Credit"))

print("Status validation:", validate_transaction_status("Success"))

print("Invalid amount:", validate_amount(-500))

print("Invalid type:", validate_transaction_type("Transfer"))
