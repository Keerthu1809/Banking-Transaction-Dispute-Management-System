
from database.db_connection import get_db_connection
from werkzeug.security import generate_password_hash


# 1. Add a new employee
def add_employee(username, password, role):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        password_hash = generate_password_hash(password)

        query = """
            INSERT INTO Employees (username, password_hash, role)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (username, password_hash, role))
        connection.commit()

        print("Employee added successfully!")
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 2. View all employees
def view_employees():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT employee_id, username, role, created_at
            FROM Employees
            ORDER BY employee_id
        """)
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 3. Search employee by ID
def search_employee(employee_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT employee_id, username, role, created_at
            FROM Employees
            WHERE employee_id = %s
        """, (employee_id,))

        return cursor.fetchone()

    finally:
        cursor.close()
        connection.close()


# 4. Update employee details
def update_employee(employee_id, username, role):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE Employees
            SET username = %s, role = %s
            WHERE employee_id = %s
        """, (username, role, employee_id))

        connection.commit()
        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# 5. Delete employee
def delete_employee(employee_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            DELETE FROM Employees
            WHERE employee_id = %s
        """, (employee_id,))

        connection.commit()
        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
