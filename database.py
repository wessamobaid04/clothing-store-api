import os

from motor.motor_asyncio import AsyncIOMotorClient

# MongoDB connection
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017")

client = AsyncIOMotorClient(MONGO_URI)
db = client.clothing
tables_collection = db.product
products_collection = db["products"]
user_collection = db["users"]
order_collection = db["orders"]
cart_collection=db["carts"]
