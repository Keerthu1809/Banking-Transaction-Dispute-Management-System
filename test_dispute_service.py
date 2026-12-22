
from models.dispute import Dispute

from services.dispute_service import (
    add_dispute,
    view_disputes,
    search_dispute,
    update_dispute,
    delete_dispute
)

d1 = Dispute(
    201,
    101,
    "Amount debited but not credited",
    "Open"
)

add_dispute(d1)

print("\n--- View Disputes ---")
view_disputes()

print("\n--- Search Dispute ---")
search_dispute(201)

print("\n--- Update Dispute ---")
update_dispute(201, "Resolved")

print("\n--- Delete Dispute ---")
delete_dispute(201)

print("\n--- Final Dispute List ---")
view_disputes()

