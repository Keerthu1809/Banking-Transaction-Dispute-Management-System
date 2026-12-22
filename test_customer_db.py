
from services.customer_service import view_customers

customers = view_customers()

print("Total Customers:", len(customers))

for customer in customers:
    print(customer)
