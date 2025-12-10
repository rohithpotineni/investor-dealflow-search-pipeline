from pymongo import MongoClient

def get_mongo_client():
    return MongoClient(
        "mongodb://admin:admin123@localhost:27017/",
        serverSelectionTimeoutMS=5000
    )

def save_result_to_mongo(query, result_text):
    client = get_mongo_client()
    db = client["investor_matching"]
    collection = db["pipeline_results"]

    record = {
        "query": query,
        "result": result_text
    }

    collection.insert_one(record)
    print("✅ Saved to MongoDB")
