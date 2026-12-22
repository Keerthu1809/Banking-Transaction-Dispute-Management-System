
from database.db_connection import get_db_connection
from werkzeug.security import check_password_hash


def authenticate_employee(username, password):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT employee_id, username, password_hash, role
            FROM Employees
            WHERE username = %s
        """

        cursor.execute(query, (username,))
        employee = cursor.fetchone()

        if employee is None:
            return None

        if not check_password_hash(
            employee["password_hash"], password
        ):
            return None

        # Never send the password hash to the web page
        employee.pop("password_hash")

        return employee

    finally:
        cursor.close()
        connection.close()
