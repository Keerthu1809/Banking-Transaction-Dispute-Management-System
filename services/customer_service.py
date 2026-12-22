
from database.db_connection import get_db_connection


# 1. Add Customer
def add_customer(customer_name, email, phone):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO Customers (customer_name, email, phone)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (customer_name, email, phone))
        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 2. View All Customers
def view_customers():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM Customers ORDER BY customer_id"
        )
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 3. Search Customers
def search_customers(search_term):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT * FROM Customers
            WHERE CAST(customer_id AS CHAR) LIKE %s
               OR customer_name LIKE %s
               OR email LIKE %s
               OR phone LIKE %s
            ORDER BY customer_id
        """

        search_value = f"%{search_term}%"

        cursor.execute(
            query,
            (search_value, search_value,
             search_value, search_value)
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 4. Get Customer by ID
def get_customer_by_id(customer_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM Customers WHERE customer_id = %s",
            (customer_id,)
        )

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# 5. Update Customer
def update_customer(customer_id, customer_name, email, phone):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT customer_id FROM Customers WHERE customer_id = %s",
            (customer_id,)
        )

        if cursor.fetchone() is None:
            return False

        query = """
            UPDATE Customers
            SET customer_name = %s,
                email = %s,
                phone = %s
            WHERE customer_id = %s
        """

        cursor.execute(
            query,
            (customer_name, email, phone, customer_id)
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 6. Delete Customer
def delete_customer(customer_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        # Check whether the customer has transactions
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM Transactions
            WHERE customer_id = %s
            """,
            (customer_id,)
        )

        transaction_count = cursor.fetchone()[0]

        if transaction_count > 0:
            return "has_transactions"

        # Delete customer if no transactions are linked
        cursor.execute(
            "DELETE FROM Customers WHERE customer_id = %s",
            (customer_id,)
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
