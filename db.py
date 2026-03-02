import datetime
from pymongo import MongoClient

# --- MongoDB Setup ---
client = MongoClient("mongodb://localhost:27017/")
db = client["delivery_db"]

# Collections
senders_col = db["senders"]
recipients_col = db["recipients"]
packages_col = db["packages"]
shipments_col = db["shipments"]
tracking_updates_col = db["tracking_updates"]

def seed_db():
    if senders_col.count_documents({}) == 0:
        senders_col.insert_many([
            {"id": 1, "name": "Alice Smith", "address": "123 Maple St, NY", "phone": "555-0101", "email": "alice@example.com"},
            {"id": 2, "name": "Bob Johnson", "address": "456 Oak Ave, LA", "phone": "555-0202", "email": "bob@example.com"}
        ])
    if recipients_col.count_documents({}) == 0:
        recipients_col.insert_many([
            {"id": 1, "name": "Charlie Brown", "address": "789 Pine Rd, CHI", "phone": "555-0303", "email": "charlie@example.com"},
            {"id": 2, "name": "Daisy Miller", "address": "321 Elm St, SEA", "phone": "555-0404", "email": "daisy@example.com"}
        ])
    if packages_col.count_documents({}) == 0:
        packages_col.insert_one({
            "id": 1, 
            "tracking_number": "TRK123456", 
            "sender_id": 1, 
            "recipient_id": 1, 
            "weight": 2.5, 
            "dimensions": "10x10x10", 
            "status": "in_transit"
        })
    if shipments_col.count_documents({}) == 0:
        shipments_col.insert_one({
            "id": 1, 
            "package_id": 1, 
            "origin_hub": "New York", 
            "destination_hub": "Chicago Hub", 
            "estimated_delivery": (datetime.datetime.now() + datetime.timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S")
        })
    if tracking_updates_col.count_documents({}) == 0:
        tracking_updates_col.insert_many([
            {
                "id": 1, 
                "package_id": 1, 
                "location": "New York Hub", 
                "status": "picked_up", 
                "timestamp": "2024-03-20 08:00:00", 
                "description": "Package picked up from sender"
            },
            {
                "id": 2, 
                "package_id": 1, 
                "location": "New York Transit Center", 
                "status": "in_transit", 
                "timestamp": "2024-03-20 14:00:00", 
                "description": "Package sorted at New York center"
            }
        ])

if __name__ == "__main__":
    seed_db()
