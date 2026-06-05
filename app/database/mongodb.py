from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
import os

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")
db_name = os.getenv("DB_NAME")

if not mongo_uri:
    raise ValueError("MONGO_URI not found")

if not db_name:
    raise ValueError("DB_NAME not found")

client = AsyncIOMotorClient(mongo_uri)

db = client[db_name]

user_collection = db["users"]