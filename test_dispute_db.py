
from services.dispute_service import view_disputes

disputes = view_disputes()

print("Total Disputes:", len(disputes))

for dispute in disputes:
    print(dispute)
