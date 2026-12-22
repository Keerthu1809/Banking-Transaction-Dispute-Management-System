
from models.employee import Employee
from services.auth_service import register_employee, login_employee

# Register employee
employee1 = Employee(101, "keerthana", "test123", "Admin")

register_employee(employee1)

# Test valid login
print("\n--- Valid Login ---")
login_employee("keerthana", "test123")

# Test invalid login
print("\n--- Invalid Login ---")
login_employee("keerthana", "wrong123")
