
import os
from pathlib import Path

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from dotenv import load_dotenv

from services.auth_service import authenticate_employee

from routes.customer_routes import customer_bp
from routes.transaction_routes import transaction_bp
from routes.dispute_routes import dispute_bp
from routes.report_routes import report_bp


PROJECT_ROOT = Path(__file__).resolve().parent

load_dotenv(PROJECT_ROOT / ".env")


app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is missing from .env")


# Register all application modules
app.register_blueprint(customer_bp)
app.register_blueprint(transaction_bp)
app.register_blueprint(dispute_bp)
app.register_blueprint(report_bp)


# Employee Login
@app.route("/", methods=["GET", "POST"])
def home():

    if "employee_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        employee = authenticate_employee(username, password)

        if employee:

            session.clear()

            session["employee_id"] = employee["employee_id"]
            session["username"] = employee["username"]
            session["role"] = employee["role"]

            return redirect(url_for("dashboard"))

        flash("Invalid username or password.", "error")

    return render_template("login.html")


# Employee Dashboard
@app.route("/dashboard")
def dashboard():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    return render_template(
        "dashboard.html",
        username=session["username"],
        role=session["role"]
    )


# Employee Logout
@app.route("/logout", methods=["POST"])
def logout():

    session.clear()

    flash("You have logged out successfully.", "success")

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
