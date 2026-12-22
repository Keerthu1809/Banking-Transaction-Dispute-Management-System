
from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    session,
    send_file
)

from io import BytesIO
from datetime import datetime

import pandas as pd

from services.report_service import (
    get_report_summary,
    get_customer_report,
    get_transaction_report,
    get_dispute_report
)


report_bp = Blueprint(
    "reports",
    __name__,
    url_prefix="/reports"
)


# 1. Reports Dashboard
@report_bp.route("/")
def report_dashboard():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    summary = get_report_summary()

    return render_template(
        "reports.html",
        summary=summary,
        username=session.get("username"),
        role=session.get("role")
    )


# 2. Export All Reports to Excel
@report_bp.route("/export/excel")
def export_excel():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    customers = get_customer_report()
    transactions = get_transaction_report()
    disputes = get_dispute_report()

    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:

        pd.DataFrame(customers).to_excel(
            writer,
            sheet_name="Customers",
            index=False
        )

        pd.DataFrame(transactions).to_excel(
            writer,
            sheet_name="Transactions",
            index=False
        )

        pd.DataFrame(disputes).to_excel(
            writer,
            sheet_name="Disputes",
            index=False
        )

    output.seek(0)

    filename = (
        "Banking_Report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".xlsx"
    )

    return send_file(
        output,
        as_attachment=True,
        download_name=filename,
        mimetype=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        )
    )


# 3. Export Transaction Report to CSV
@report_bp.route("/export/transactions-csv")
def export_transactions_csv():

    if "employee_id" not in session:
        return redirect(url_for("home"))

    transactions = get_transaction_report()

    dataframe = pd.DataFrame(transactions)

    csv_data = dataframe.to_csv(index=False)

    output = BytesIO(
        csv_data.encode("utf-8-sig")
    )

    filename = (
        "Transaction_Report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".csv"
    )

    return send_file(
        output,
        as_attachment=True,
        download_name=filename,
        mimetype="text/csv"
    )

