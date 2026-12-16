import os
import pandas as pd
from pathlib import Path

# Store downloaded AI models on D drive
BASE_DIR = Path(__file__).resolve().parent.parent

os.environ["HF_HOME"] = str(BASE_DIR / "model_cache")

from sentence_transformers import SentenceTransformer

# Load cleaned dataset
df = pd.read_csv(BASE_DIR / "data" / "products.csv")

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Combine product information
df["text"] = (
    df["name"].fillna("") + " " +
    df["category"].fillna("") + " " +
    df["brand"].fillna("") + " " +
    df["description"].fillna("")
)

# Generate embeddings
embeddings = model.encode(
    df["text"].tolist(),
    batch_size=32,
    show_progress_bar=True,
    normalize_embeddings=True
)

print("Embedding generation completed!")
print("Embedding shape:", embeddings.shape)

print("\nFirst product embedding:")
print(embeddings[0][:10])