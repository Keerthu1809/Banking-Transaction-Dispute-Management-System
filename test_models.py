
from models.transaction import Transaction
from models.employee import Employee
from models.dispute import Dispute

# Create Transaction object
t1 = Transaction(101, "REF1001", 5000, "Credit", "Success")

# Create Employee object
e1 = Employee(101, "Keerthana", "Admin")

# Create Dispute object
d1 = Dispute(201, 101, "Amount not credited", "Open")

print("All models imported successfully!")

t1.display_details()
e1.display_details()
d1.display_details()
