
from database.db_connection import get_db_connection


# 1. View All Disputes
def view_disputes():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                d.dispute_id,
                d.transaction_id,
                t.reference_number,
                c.customer_name,
                t.amount,
                t.transaction_type,
                d.employee_id,
                e.username AS employee_name,
                d.reason,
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
            ORDER BY d.dispute_id DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 2. Search Disputes
def search_disputes(search_term):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                d.dispute_id,
                d.transaction_id,
                t.reference_number,
                c.customer_name,
                t.amount,
                t.transaction_type,
                d.employee_id,
                e.username AS employee_name,
                d.reason,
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
            WHERE
                CAST(d.dispute_id AS CHAR) LIKE %s
                OR CAST(d.transaction_id AS CHAR) LIKE %s
                OR t.reference_number LIKE %s
                OR c.customer_name LIKE %s
                OR d.reason LIKE %s
                OR d.status LIKE %s
                OR e.username LIKE %s
            ORDER BY d.dispute_id DESC
        """

        value = f"%{search_term}%"

        cursor.execute(
            query,
            (value, value, value, value,
             value, value, value)
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 3. Get Transactions Without Existing Disputes
def get_available_transactions():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                t.transaction_id,
                t.reference_number,
                c.customer_name,
                t.amount,
                t.transaction_type
            FROM Transactions t
            INNER JOIN Customers c
                ON t.customer_id = c.customer_id
            LEFT JOIN Disputes d
                ON t.transaction_id = d.transaction_id
            WHERE d.dispute_id IS NULL
            ORDER BY t.transaction_id DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 4. Get Employees for Assignment
def get_dispute_employees():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT employee_id, username, role
            FROM Employees
            WHERE role IN ('Employee', 'Supervisor')
            ORDER BY employee_id
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 5. Add New Dispute
def add_dispute(transaction_id, employee_id, reason):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT transaction_id FROM Transactions WHERE transaction_id = %s",
            (transaction_id,)
        )

        if cursor.fetchone() is None:
            raise ValueError("Transaction does not exist.")

        cursor.execute(
            "SELECT dispute_id FROM Disputes WHERE transaction_id = %s",
            (transaction_id,)
        )

        if cursor.fetchone() is not None:
            raise ValueError("This transaction already has a dispute.")

        cursor.execute(
            """
            SELECT employee_id FROM Employees
            WHERE employee_id = %s
            AND role IN ('Employee', 'Supervisor')
            """,
            (employee_id,)
        )

        if cursor.fetchone() is None:
            raise ValueError("Please select a valid employee.")

        query = """
            INSERT INTO Disputes
            (transaction_id, employee_id, reason, status)
            VALUES (%s, %s, %s, 'Open')
        """

        cursor.execute(query, (transaction_id, employee_id, reason))

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 6. Update Dispute
def update_dispute(dispute_id, employee_id, reason, status):

    allowed_statuses = {
        "Open",
        "In Progress",
        "Resolved"
    }

    if status not in allowed_statuses:
        raise ValueError("Invalid dispute status.")

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT employee_id FROM Employees
            WHERE employee_id = %s
            AND role IN ('Employee', 'Supervisor')
            """,
            (employee_id,)
        )

        if cursor.fetchone() is None:
            raise ValueError("Please select a valid employee.")

        cursor.execute(
            """
            UPDATE Disputes
            SET employee_id = %s,
                reason = %s,
                status = %s
            WHERE dispute_id = %s
            """,
            (employee_id, reason, status, dispute_id)
        )

        connection.commit()

        cursor.execute(
            "SELECT dispute_id FROM Disputes WHERE dispute_id = %s",
            (dispute_id,)
        )

        return cursor.fetchone() is not None

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 7. Delete Dispute
def delete_dispute(dispute_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM Disputes WHERE dispute_id = %s",
            (dispute_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
