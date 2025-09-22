from pymongo import MongoClient

MONGO_URI = "mongodb+srv://architagsindigi_db_user:aKCY8By3dBwfILxW@cluster0.gahmfep.mongodb.net/jobaggregator?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(MONGO_URI)

db = client["jobs_db"]
jobs_collection = db.jobs

# Test fetching documents
try:
    count = jobs_collection.count_documents({})
    print(f"Connected to MongoDB! Jobs in collection: {count}")
except Exception as e:
    print(f"MongoDB connection failed: {e}")
