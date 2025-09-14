from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

import os

load_dotenv()  # Load from .env file

MONGODB_URI = os.getenv("MONGODB_URI")

client = AsyncIOMotorClient(MONGODB_URI)
#db = client.get_default_database(sicario)  # Uses database from the URI
db = client["mongo"]

products_collection = db["products"]
