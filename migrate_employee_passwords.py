
from database.db_connection import get_db_connection
from werkzeug.security import generate_password_hash

connection = get_db_connection()
cursor = connection.cursor()

try:
    cursor.execute(
        "SELECT employee_id, password_hash FROM Employees"
    )

    employees = cursor.fetchall()
    updated_count = 0

    for employee_id, stored_password in employees:

        # Skip passwords that are already hashed
        if stored_password.startswith(("scrypt:", "pbkdf2:")):
            continue

        hashed_password = generate_password_hash(stored_password)

        cursor.execute(
            """
            UPDATE Employees
            SET password_hash = %s
            WHERE employee_id = %s
            """,
            (hashed_password, employee_id)
        )

        updated_count += 1

    connection.commit()

    print("Password migration completed successfully!")
    print("Employees updated:", updated_count)

except Exception as error:
    connection.rollback()
    print("Migration failed:", error)

finally:
    cursor.close()
    connection.close()
