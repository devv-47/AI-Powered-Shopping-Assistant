
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

os.environ["HF_HOME"] = str(BASE_DIR / "model_cache")

import chromadb
from sentence_transformers import SentenceTransformer
from query_processor import process_query

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to existing database
client = chromadb.PersistentClient(
    path=str(BASE_DIR / "chroma_db")
)

collection = client.get_collection(
    name="products",
    embedding_function=None
)


def search_products(query, top_k=5):

    # Extract semantic query and metadata filters
    search_text, filters = process_query(query)

    # Generate query embedding
    query_embedding = model.encode(
        [search_text],
        normalize_embeddings=True
    ).tolist()

    # Prepare search parameters
    search_params = {
        "query_embeddings": query_embedding,
        "n_results": top_k
    }

    # Apply metadata filtering
    if filters is not None:
        search_params["where"] = filters

    # Perform vector search
    results = collection.query(**search_params)
    # Relevance threshold
    MAX_DISTANCE = 0.65

    valid_indices = [
        i for i, distance in enumerate(results["distances"][0])
        if distance <= MAX_DISTANCE
    ]

    # Remove irrelevant results
    for key in ["ids", "documents", "metadatas", "distances"]:
        if results.get(key) is not None:
            results[key][0] = [
            results[key][0][i]
            for i in valid_indices ]
    return results


if __name__ == "__main__":

    query = input("Enter your search: ")

    results = search_products(query)

    if not results["ids"][0]:
        print("No matching products found.")

    else:

        print("\nRecommended products:\n")

        for i, product in enumerate(
            results["metadatas"][0]
        ):

            print("Product:", product["name"])
            print("Brand:", product["brand"])
            print("Price:", product["price"])
            print("Category:", product["category"])
            print("Distance:", results["distances"][0][i])
            print("-" * 40)
