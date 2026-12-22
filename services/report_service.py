
from database.db_connection import get_db_connection


# 1. Get Dashboard Report Summary
def get_report_summary():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                (SELECT COUNT(*) FROM Customers)
                    AS total_customers,

                (SELECT COUNT(*) FROM Transactions)
                    AS total_transactions,

                (SELECT COUNT(*) FROM Disputes)
                    AS total_disputes,

                (SELECT COUNT(*) FROM Disputes
                 WHERE status = 'Open')
                    AS open_disputes,

                (SELECT COUNT(*) FROM Disputes
                 WHERE status = 'In Progress')
                    AS in_progress_disputes,

                (SELECT COUNT(*) FROM Disputes
                 WHERE status = 'Resolved')
                    AS resolved_disputes,

                (SELECT COUNT(*) FROM Transactions
                 WHERE status = 'Success')
                    AS successful_transactions,

                (SELECT COUNT(*) FROM Transactions
                 WHERE status = 'Failed')
                    AS failed_transactions
        """

        cursor.execute(query)
        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# 2. Get Customer Report Data
def get_customer_report():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                customer_id,
                customer_name,
                email,
                phone,
                created_at
            FROM Customers
            ORDER BY customer_id
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 3. Get Transaction Report Data
def get_transaction_report():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                t.transaction_id,
                t.reference_number,
                c.customer_name,
                t.amount,
                t.transaction_type,
                t.status,
                t.transaction_date
            FROM Transactions t
            INNER JOIN Customers c
                ON t.customer_id = c.customer_id
            ORDER BY t.transaction_id
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 4. Get Dispute Report Data
def get_dispute_report():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                d.dispute_id,
                t.reference_number,
                c.customer_name,
                t.amount,
                d.reason,
                e.username AS assigned_employee,
                d.status,
                d.created_at,
                d.updated_at
            FROM Disputes d
            INNER JOIN Transactions t
                ON d.transaction_id = t.transaction_id
            INNER JOIN Customers c
                ON t.customer_id = c.customer_id
            LEFT JOIN Employees e
                ON d.employee_id = e.employee_id
            ORDER BY d.dispute_id
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()
