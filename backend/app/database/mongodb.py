
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE", "deeptrace")

if not MONGODB_URI:
    raise ValueError("MONGODB_URI is missing from .env")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=10000
)

db = client[MONGODB_DATABASE]


def test_connection():
    try:
        client.admin.command("ping")
        print("MongoDB connection successful!")
        print("Database:", MONGODB_DATABASE)
        return True

    except Exception as error:
        print("MongoDB connection failed:", error)
        return False
