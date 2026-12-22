
from decimal import Decimal, InvalidOperation
from uuid import uuid4

from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for,
    flash
)

from mysql.connector import IntegrityError

from services.transaction_service import (
    view_transactions,
    search_transactions,
    add_transaction as save_transaction,
    update_transaction_status as save_status,
    delete_transaction as remove_transaction
)

from services.customer_service import view_customers


transaction_bp = Blueprint(
    "transaction",
    __name__,
    url_prefix="/transactions"
)


# 1. View and Search Transactions
@transaction_bp.route("/")
def transaction_list():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    search_term = request.args.get("q", "").strip()

    if search_term:
        transactions = search_transactions(search_term)
    else:
        transactions = view_transactions()

    customers = view_customers()

    return render_template(
        "transactions.html",
        transactions=transactions,
        customers=customers,
        username=session.get("username"),
        role=session.get("role"),
        search_term=search_term
    )


# 2. Add Transaction
@transaction_bp.route("/add", methods=["POST"])
def create_transaction():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    customer_id = request.form.get("customer_id", "").strip()
    amount_input = request.form.get("amount", "").strip()
    transaction_type = request.form.get(
        "transaction_type", ""
    ).strip()

    if not customer_id or not amount_input or not transaction_type:
        flash("Please complete all transaction fields.", "error")
        return redirect(url_for("transaction.transaction_list"))

    try:
        customer_id = int(customer_id)
        amount = Decimal(amount_input)

        if customer_id <= 0:
            raise ValueError("Invalid customer ID.")

        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be positive.")

        if transaction_type not in ("Credit", "Debit"):
            raise ValueError("Invalid transaction type.")

        reference_number = "TXN" + uuid4().hex[:12].upper()

        save_transaction(
            reference_number,
            customer_id,
            amount,
            transaction_type,
            "Pending"
        )

        flash(
            f"Transaction created successfully! Reference: {reference_number}",
            "success"
        )

    except (InvalidOperation, ValueError):
        flash("Please enter valid transaction details.", "error")

    except IntegrityError:
        flash("Selected customer does not exist.", "error")

    except Exception:
        flash("Unable to create transaction.", "error")

    return redirect(url_for("transaction.transaction_list"))


# 3. Update Transaction Status
@transaction_bp.route(
    "/<int:transaction_id>/update-status",
    methods=["POST"]
)
def change_transaction_status(transaction_id):

    if "employee_id" not in session:
        return redirect(url_for("home"))

    new_status = request.form.get("status", "").strip()

    if new_status not in ("Pending", "Success", "Failed"):
        flash("Invalid transaction status.", "error")
        return redirect(url_for("transaction.transaction_list"))

    try:
        updated = save_status(transaction_id, new_status)

        if updated:
            flash(
                f"Transaction #{transaction_id} status updated to {new_status}.",
                "success"
            )
        else:
            flash("Transaction record not found.", "error")

    except Exception:
        flash("Unable to update transaction status.", "error")

    return redirect(url_for("transaction.transaction_list"))


# 4. Delete Transaction
@transaction_bp.route(
    "/<int:transaction_id>/delete",
    methods=["POST"]
)
def remove_transaction_record(transaction_id):

    if "employee_id" not in session:
        return redirect(url_for("home"))

    try:
        result = remove_transaction(transaction_id)

        if result == "deleted":
            flash(
                f"Transaction #{transaction_id} deleted successfully!",
                "success"
            )

        elif result == "has_disputes":
            flash(
                "This transaction cannot be deleted because a dispute is linked to it.",
                "error"
            )

        else:
            flash("Transaction record not found.", "error")

    except IntegrityError:
        flash(
            "Transaction cannot be deleted because related records exist.",
            "error"
        )

    except Exception:
        flash("Unable to delete transaction.", "error")

    return redirect(url_for("transaction.transaction_list"))
