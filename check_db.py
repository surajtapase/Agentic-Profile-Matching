import chromadb

client = chromadb.PersistentClient(path="./db")

collection = client.get_collection("resumes")

print("Count:", collection.count())

if collection.count() > 0:
    data = collection.get(limit=3)

    print("IDs:")
    print(data["ids"])

    print("\nDocuments:")
    print(data["documents"])