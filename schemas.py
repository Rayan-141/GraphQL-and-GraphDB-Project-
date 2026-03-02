import datetime
from graphene import ObjectType, String, Int, List, Field, Float, Mutation, InputObjectType, Schema
from db import packages_col, shipments_col, tracking_updates_col, senders_col, recipients_col
from models import PackageObject, ShipmentObject, RecipientObject, TrackingUpdateObject

# --- Mutations ---

class CreateShipmentInput(InputObjectType):
    sender_id = Int(required=True)
    recipient_id = Int(required=True)
    weight = Float(required=True)
    dimensions = String(required=True)

class CreateShipment(Mutation):
    class Arguments:
        input = CreateShipmentInput(required=True)

    package = Field(PackageObject)

    @staticmethod
    def mutate(root, info, input):
        last_pkg = packages_col.find_one(sort=[("id", -1)])
        new_package_id = (last_pkg["id"] + 1) if last_pkg else 1
        new_tracking_number = f"TRK{100000 + new_package_id}"
        
        new_package = {
            "id": new_package_id,
            "tracking_number": new_tracking_number,
            "sender_id": input.sender_id,
            "recipient_id": input.recipient_id,
            "weight": input.weight,
            "dimensions": input.dimensions,
            "status": "created"
        }
        packages_col.insert_one(new_package)
        
        last_shipment = shipments_col.find_one(sort=[("id", -1)])
        new_shipment_id = (last_shipment["id"] + 1) if last_shipment else 1
        
        new_shipment = {
            "id": new_shipment_id,
            "package_id": new_package_id,
            "origin_hub": "Processing Center",
            "destination_hub": "Pending",
            "estimated_delivery": (datetime.datetime.now() + datetime.timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S")
        }
        shipments_col.insert_one(new_shipment)
        
        return CreateShipment(package=new_package)

class UpdateTrackingInput(InputObjectType):
    package_id = Int(required=True)
    location = String(required=True)
    status = String(required=True)
    description = String(required=True)

class UpdateTracking(Mutation):
    class Arguments:
        input = UpdateTrackingInput(required=True)

    tracking_update = Field(TrackingUpdateObject)

    @staticmethod
    def mutate(root, info, input):
        packages_col.update_one({"id": input.package_id}, {"$set": {"status": input.status}})
        
        last_update = tracking_updates_col.find_one(sort=[("id", -1)])
        new_update_id = (last_update["id"] + 1) if last_update else 1
        
        new_update = {
            "id": new_update_id,
            "package_id": input.package_id,
            "location": input.location,
            "status": input.status,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "description": input.description
        }
        tracking_updates_col.insert_one(new_update)
        
        return UpdateTracking(tracking_update=new_update)

class MutationQuery(ObjectType):
    create_shipment = CreateShipment.Field()
    update_tracking = UpdateTracking.Field()

# --- Root Query ---

class Query(ObjectType):
    package = Field(PackageObject, tracking_number=String())
    shipments = List(ShipmentObject, origin_hub=String())
    recipient = Field(RecipientObject, id=Int())
    
    @staticmethod
    def resolve_package(root, info, tracking_number):
        return packages_col.find_one({"tracking_number": tracking_number})

    @staticmethod
    def resolve_shipments(root, info, origin_hub=None):
        if origin_hub:
            return list(shipments_col.find({"origin_hub": {"$regex": f"^{origin_hub}$", "$options": "i"}}))
        return list(shipments_col.find({}))

    @staticmethod
    def resolve_recipient(root, info, id):
        return recipients_col.find_one({"id": id})

schema = Schema(query=Query, mutation=MutationQuery)
