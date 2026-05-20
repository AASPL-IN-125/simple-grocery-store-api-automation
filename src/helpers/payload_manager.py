Create_Cart_payload = {}

# add_item_payload = {
# "productId": {{productId}}
# }

update_item_payload = {
    "quantity": 2
}

update_item_payload_2 = {
"quantity": 2
}

replace_item_payload = {
"productId": 4646,
"quantity": 3
}

# payloads/user_payload.py
import uuid

def register_client_payload():
    unique_id = uuid.uuid4().hex[:6]

    return {
        "clientName": "Rushikesh",
        "clientEmail": f"rushikesh{unique_id}@example.com"
    }

