
def validate_amount(amount):

    if amount <= 0:
        return False

    return True


def validate_transaction_type(transaction_type):

    if transaction_type not in ["Credit", "Debit"]:
        return False

    return True
