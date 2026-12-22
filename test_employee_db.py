
from services.employee_service import view_employees

employees = view_employees()

print("Total Employees:", len(employees))

for employee in employees:
    print(employee)
