import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path="./db")

print("Collections:", client.list_collections())

collection = client.get_or_create_collection("resumes")

print("Collection Count:", collection.count())

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def search_resumes(query: str, top_k: int = 10):

    query_embedding = embedding_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    candidates = []

    for i in range(len(results["documents"][0])):

        candidates.append({
            "candidate_id": results["ids"][0][i],
            "resume": results["documents"][0][i],
            "score": results["distances"][0][i]
        })

    print("Collection Count:", collection.count())

    return candidates