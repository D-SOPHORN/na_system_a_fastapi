import os

from bson import ObjectId
from pymongo import MongoClient

# Same user/password as the mongodb container gets from .env (MONGO_INITDB_ROOT_*)
USERNAME = os.getenv("MONGO_INITDB_ROOT_USERNAME", "admin")
PASSWORD = os.getenv("MONGO_INITDB_ROOT_PASSWORD", "adminadmin")
HOST = os.getenv("MONGO_HOST", "localhost")
PORT = int(os.getenv("MONGO_PORT", "27017"))

client = MongoClient(f"mongodb://{USERNAME}:{PASSWORD}@{HOST}:{PORT}")
db = client["database"]


def create_collection(name: str):
    collections = db.list_collection_names()
    if name not in collections:
        db.create_collection(name)


def create_user(name: str = "DARA SOPHORN", id: str = "e20221520"):
    result = db["user"].insert_one({"name": name, "id": id})
    return result.inserted_id


def read_user(user_id: str = None):
    query = {"_id": ObjectId(user_id)} if user_id else {}
    cursor = db["user"].find(query)
    result = []
    for doc in cursor:
        result.append(doc)
    print(result)
    return result


def delete_user(user_id: str):
    db["user"].delete_one({
        "_id": ObjectId(user_id)
    })


def update_user(user_id: str, name: str):
    db["user"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"name": name}}
    )


if __name__ == "__main__":
    create_collection("user")
    create_user()
    read_user()
    print(db.list_collection_names())
