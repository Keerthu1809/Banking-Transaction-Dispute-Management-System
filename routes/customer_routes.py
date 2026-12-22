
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

from services.customer_service import (
    view_customers,
    search_customers,
    get_customer_by_id,
    add_customer as save_customer,
    update_customer as save_customer_update,
    delete_customer as remove_customer
)


customer_bp = Blueprint(
    "customer",
    __name__,
    url_prefix="/customers"
)


# 1. View and Search Customers
@customer_bp.route("/")
def customer_list():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    search_term = request.args.get("q", "").strip()

    if search_term:
        customers = search_customers(search_term)
    else:
        customers = view_customers()

    return render_template(
        "customers.html",
        customers=customers,
        username=session.get("username"),
        role=session.get("role"),
        search_term=search_term
    )


# 2. Add Customer
@customer_bp.route("/add", methods=["POST"])
def create_customer():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    customer_name = request.form.get("customer_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()

    if not customer_name or not email or not phone:
        flash("Please complete all customer fields.", "error")
        return redirect(url_for("customer.customer_list"))

    try:
        save_customer(customer_name, email, phone)
        flash("Customer added successfully!", "success")

    except IntegrityError:
        flash("This email address already exists.", "error")

    except Exception:
        flash("Unable to add customer.", "error")

    return redirect(url_for("customer.customer_list"))


# 3. Edit Customer
@customer_bp.route("/<int:customer_id>/edit", methods=["GET", "POST"])
def edit_customer(customer_id):

    if "employee_id" not in session:
        return redirect(url_for("home"))

    customer = get_customer_by_id(customer_id)

    if customer is None:
        flash("Customer record not found.", "error")
        return redirect(url_for("customer.customer_list"))

    if request.method == "POST":

        customer_name = request.form.get(
            "customer_name", ""
        ).strip()

        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()

        if not customer_name or not email or not phone:
            flash("Please complete all fields.", "error")

        else:
            try:
                save_customer_update(
                    customer_id,
                    customer_name,
                    email,
                    phone
                )

                flash("Customer updated successfully!", "success")

                return redirect(
                    url_for("customer.customer_list")
                )

            except IntegrityError:
                flash("This email is already used by another customer.", "error")

            except Exception:
                flash("Unable to update customer.", "error")

    return render_template(
        "edit_customer.html",
        customer=customer,
        username=session.get("username"),
        role=session.get("role")
    )


# 4. Delete Customer
@customer_bp.route("/<int:customer_id>/delete", methods=["POST"])
def delete_customer(customer_id):

    if "employee_id" not in session:
        return redirect(url_for("home"))

    try:
        result = remove_customer(customer_id)

        if result == "deleted":
            flash("Customer deleted successfully!", "success")

        elif result == "has_transactions":
            flash(
                "Cannot delete this customer because transactions are linked to this account.",
                "error"
            )

        else:
            flash("Customer record not found.", "error")

    except IntegrityError:
        flash(
            "Customer cannot be deleted because related records exist.",
            "error"
        )

    except Exception:
        flash("Unable to delete customer.", "error")

    return redirect(url_for("customer.customer_list"))
