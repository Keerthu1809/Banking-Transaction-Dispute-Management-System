
class Employee:

    def __init__(self, employee_id, username, password, role):

        self.employee_id = employee_id
        self.username = username
        self.password = password
        self.role = role

    def display_details(self):

        print("Employee ID:", self.employee_id)
        print("Username:", self.username)
        print("Role:", self.role)
