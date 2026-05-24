import os
import chromadb
from sentence_transformers import SentenceTransformer

resume_folder = "resumes"

print("Resume Folder:", os.path.abspath(resume_folder))
print("Files Found:", os.listdir(resume_folder))

client = chromadb.PersistentClient(path="./db")

# Start fresh
try:
    client.delete_collection("resumes")
    print("Old collection deleted")
except:
    pass

collection = client.create_collection("resumes")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

count = 0

for filename in os.listdir(resume_folder):

    filepath = os.path.join(resume_folder, filename)

    print(f"Processing: {filename}")

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    embedding = model.encode(text).tolist()

    collection.add(
        ids=[filename],
        documents=[text],
        embeddings=[embedding]
    )

    count += 1

    print(f"Added: {filename}")

print("\nTotal Added:", count)
print("Collection Count:", collection.count())