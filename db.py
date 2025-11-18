from pymongo import MongoClient

# для начала считаем, что Mongo локально на 27017
MONGO_URI = "mongodb://localhost:27017/"

client = MongoClient(MONGO_URI)

db = client["seacargos_fastapi"]
shipments_collection = db["shipments"]