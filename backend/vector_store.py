import chromadb
from embeddings import df, embeddings, BASE_DIR

# Create persistent database
client = chromadb.PersistentClient(
    path=str(BASE_DIR / "chroma_db")
)

# Create collection
collection = client.get_or_create_collection(
    name="products",
    embedding_function=None,
    metadata={"hnsw:space": "cosine"}
)

# Prepare product metadata
metadata = []

for _, row in df.iterrows():
    metadata.append({
        "name": str(row["name"]),
        "category": str(row["category"]),
        "brand": str(row["brand"]),
        "price": float(row["price"]),
        "url": str(row["url"])
    })

# Store products in ChromaDB
collection.upsert(
    ids=df["id"].astype(str).tolist(),
    embeddings=embeddings.tolist(),
    documents=df["text"].tolist(),
    metadatas=metadata
)

print("Products stored successfully!")
print("Total products:", collection.count())