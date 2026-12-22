
from database.db_connection import get_db_connection


# 1. Add Transaction
def add_transaction(reference_number, customer_id, amount,
                    transaction_type, status="Pending"):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO Transactions
            (reference_number, customer_id, amount,
             transaction_type, status)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (reference_number, customer_id, amount,
             transaction_type, status)
        )

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 2. View All Transactions
def view_transactions():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                t.transaction_id,
                t.reference_number,
                t.customer_id,
                c.customer_name,
                t.amount,
                t.transaction_type,
                t.status,
                t.transaction_date
            FROM Transactions t
            JOIN Customers c
                ON t.customer_id = c.customer_id
            ORDER BY t.transaction_id DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 3. Search Transactions
def search_transactions(search_term):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                t.transaction_id,
                t.reference_number,
                t.customer_id,
                c.customer_name,
                t.amount,
                t.transaction_type,
                t.status,
                t.transaction_date
            FROM Transactions t
            JOIN Customers c
                ON t.customer_id = c.customer_id
            WHERE
                CAST(t.transaction_id AS CHAR) LIKE %s
                OR t.reference_number LIKE %s
                OR c.customer_name LIKE %s
                OR CAST(t.customer_id AS CHAR) LIKE %s
                OR t.transaction_type LIKE %s
                OR t.status LIKE %s
            ORDER BY t.transaction_id DESC
        """

        value = f"%{search_term}%"

        cursor.execute(
            query,
            (value, value, value, value, value, value)
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 4. Get Transaction by ID
def get_transaction_by_id(transaction_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM Transactions WHERE transaction_id = %s",
            (transaction_id,)
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# 5. Update Transaction Status
def update_transaction_status(transaction_id, status):

    allowed_statuses = {"Pending", "Success", "Failed"}

    if status not in allowed_statuses:
        raise ValueError("Invalid transaction status.")

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT transaction_id FROM Transactions WHERE transaction_id = %s",
            (transaction_id,)
        )

        if cursor.fetchone() is None:
            return False

        cursor.execute(
            """
            UPDATE Transactions
            SET status = %s
            WHERE transaction_id = %s
            """,
            (status, transaction_id)
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 6. Delete Transaction
def delete_transaction(transaction_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        # Check whether a dispute is linked to this transaction
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM Disputes
            WHERE transaction_id = %s
            """,
            (transaction_id,)
        )

        dispute_count = cursor.fetchone()[0]

        if dispute_count > 0:
            return "has_disputes"

        # Delete only when no dispute is linked
        cursor.execute(
            """
            DELETE FROM Transactions
            WHERE transaction_id = %s
            """,
            (transaction_id,)
        )

        connection.commit()

        if cursor.rowcount > 0:
            return "deleted"

        return "not_found"

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
