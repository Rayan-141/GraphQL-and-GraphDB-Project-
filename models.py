from graphene import ObjectType, String, Int, List, Field, Float
from db import recipients_col, packages_col, senders_col, tracking_updates_col

class SenderObject(ObjectType):
    id = Int()
    name = String()
    address = String()
    phone = String()
    email = String()

class RecipientObject(ObjectType):
    id = Int()
    name = String()
    address = String()
    phone = String()
    email = String()
    packages = List(lambda: PackageObject)

    @staticmethod
    def resolve_packages(root, info):
        return list(packages_col.find({"recipient_id": root["id"]}))

class TrackingUpdateObject(ObjectType):
    id = Int()
    package_id = Int()
    location = String()
    status = String()
    timestamp = String()
    description = String()

class PackageObject(ObjectType):
    id = Int()
    tracking_number = String()
    sender_id = Int()
    recipient_id = Int()
    weight = Float()
    dimensions = String()
    status = String()
    
    sender = Field(SenderObject)
    recipient = Field(RecipientObject)
    tracking_updates = List(TrackingUpdateObject)

    @staticmethod
    def resolve_sender(root, info):
        return senders_col.find_one({"id": root["sender_id"]})

    @staticmethod
    def resolve_recipient(root, info):
        return recipients_col.find_one({"id": root["recipient_id"]})

    @staticmethod
    def resolve_tracking_updates(root, info):
        return list(tracking_updates_col.find({"package_id": root["id"]}))

class ShipmentObject(ObjectType):
    id = Int()
    package_id = Int()
    origin_hub = String()
    destination_hub = String()
    estimated_delivery = String()
    
    package = Field(PackageObject)
    tracking_number = String()

    @staticmethod
    def resolve_package(root, info):
        return packages_col.find_one({"id": root["package_id"]})

    @staticmethod
    def resolve_tracking_number(root, info):
        pkg = packages_col.find_one({"id": root["package_id"]})
        return pkg["tracking_number"] if pkg else None
