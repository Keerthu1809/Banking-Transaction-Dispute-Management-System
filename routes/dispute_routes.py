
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

from services.dispute_service import (
    view_disputes,
    search_disputes,
    get_available_transactions,
    get_dispute_employees,
    add_dispute as save_dispute,
    update_dispute as save_dispute_update,
    delete_dispute as remove_dispute
)


dispute_bp = Blueprint(
    "dispute",
    __name__,
    url_prefix="/disputes"
)


# 1. View and Search Disputes
@dispute_bp.route("/")
def dispute_list():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    search_term = request.args.get("q", "").strip()

    if search_term:
        disputes = search_disputes(search_term)
    else:
        disputes = view_disputes()

    transactions = get_available_transactions()
    employees = get_dispute_employees()

    return render_template(
        "disputes.html",
        disputes=disputes,
        transactions=transactions,
        employees=employees,
        username=session.get("username"),
        role=session.get("role"),
        search_term=search_term
    )


# 2. Create Dispute
@dispute_bp.route("/add", methods=["POST"])
def create_dispute():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    transaction_id = request.form.get("transaction_id", "").strip()
    employee_id = request.form.get("employee_id", "").strip()
    reason = request.form.get("reason", "").strip()

    if not transaction_id or not employee_id or not reason:
        flash("Please complete all dispute fields.", "error")
        return redirect(url_for("dispute.dispute_list"))

    try:
        transaction_id = int(transaction_id)
        employee_id = int(employee_id)

        if transaction_id <= 0 or employee_id <= 0:
            raise ValueError("Invalid selection.")

        if len(reason) > 255:
            raise ValueError("Reason cannot exceed 255 characters.")

        dispute_id = save_dispute(
            transaction_id,
            employee_id,
            reason
        )

        flash(
            f"Dispute #{dispute_id} created successfully!",
            "success"
        )

    except IntegrityError:
        flash(
            "A dispute already exists for this transaction or the selected records are invalid.",
            "error"
        )

    except ValueError as error:
        flash(str(error), "error")

    except Exception:
        flash("Unable to create dispute.", "error")

    return redirect(url_for("dispute.dispute_list"))


# 3. Update Dispute
@dispute_bp.route("/<int:dispute_id>/update", methods=["POST"])
def change_dispute(dispute_id):

    if "employee_id" not in session:
        return redirect(url_for("home"))

    employee_id = request.form.get("employee_id", "").strip()
    reason = request.form.get("reason", "").strip()
    status = request.form.get("status", "").strip()

    if not employee_id or not reason or not status:
        flash("Please complete all update fields.", "error")
        return redirect(url_for("dispute.dispute_list"))

    try:
        employee_id = int(employee_id)

        if employee_id <= 0:
            raise ValueError("Invalid employee selection.")

        if len(reason) > 255 or not reason:
            raise ValueError("Please enter a valid dispute reason.")

        updated = save_dispute_update(
            dispute_id,
            employee_id,
            reason,
            status
        )

        if updated:
            flash(
                f"Dispute #{dispute_id} updated successfully!",
                "success"
            )
        else:
            flash("Dispute record not found.", "error")

    except ValueError as error:
        flash(str(error), "error")

    except Exception:
        flash("Unable to update dispute.", "error")

    return redirect(url_for("dispute.dispute_list"))


# 4. Delete Dispute
@dispute_bp.route("/<int:dispute_id>/delete", methods=["POST"])
def delete_dispute_record(dispute_id):

    if "employee_id" not in session:
        return redirect(url_for("home"))

    try:
        deleted = remove_dispute(dispute_id)

        if deleted:
            flash(
                f"Dispute #{dispute_id} deleted successfully!",
                "success"
            )
        else:
            flash("Dispute record not found.", "error")

    except Exception:
        flash("Unable to delete dispute.", "error")

    return redirect(url_for("dispute.dispute_list"))
