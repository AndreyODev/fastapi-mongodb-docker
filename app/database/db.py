from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27018")

db = client["cine-movie"]
collection = db["movies"]