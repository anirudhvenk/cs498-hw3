from fastapi import FastAPI
from pymongo import MongoClient
from pymongo.write_concern import WriteConcern
from pymongo.read_preferences import ReadPreference

MONGO_URI = "mongodb+srv://hw3user:johncena21@cluster0.fwwsk6v.mongodb.net/?appName=Cluster0"

client = MongoClient(MONGO_URI)
db = client["ev_db"]
base_collection = db["vehicles"]

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API is running"}

@app.post("/insert-fast")
def insert_fast(payload: dict):
    collection = base_collection.with_options(
        write_concern=WriteConcern(w=1)
    )
    result = collection.insert_one(payload)
    return {"inserted_id": str(result.inserted_id)}

@app.post("/insert-safe")
def insert_safe(payload: dict):
    collection = base_collection.with_options(
        write_concern=WriteConcern(w="majority")
    )
    result = collection.insert_one(payload)
    return {"inserted_id": str(result.inserted_id)}

@app.get("/count-tesla-primary")
def count_tesla_primary():
    collection = base_collection.with_options(
        read_preference=ReadPreference.PRIMARY
    )
    count = collection.count_documents({"make": "TESLA"})
    if count == 0:
        count = collection.count_documents({"make": "Tesla"})
    return {"count": count}

@app.get("/count-bmw-secondary")
def count_bmw_secondary():
    collection = base_collection.with_options(
        read_preference=ReadPreference.SECONDARY_PREFERRED
    )
    count = collection.count_documents({"make": "BMW"})
    if count == 0:
        count = collection.count_documents({"make": "Bmw"})
    return {"count": count}