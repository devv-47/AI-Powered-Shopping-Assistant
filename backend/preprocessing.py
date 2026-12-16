import pandas as pd
from data_loader import load_products, BASE_DIR

df = load_products()

# Select required columns
df = df[
    [
        "pid",
        "product_name",
        "product_category_tree",
        "brand",
        "discounted_price",
        "description",
        "overall_rating",
        "product_url"
    ]
].copy()

# Rename columns
df.columns = [
    "id",
    "name",
    "category",
    "brand",
    "price",
    "description",
    "rating",
    "url"
]

# Handle missing values
df["brand"] = df["brand"].fillna("Unknown")

df = df.dropna(
    subset=["price", "description"]
)

# Remove duplicate products
df = df.drop_duplicates(subset=["id"])

# Simplify category
df["category"] = df["category"].str.split(
    ">>"
).str[0].str.strip('[]" ')

# Convert ratings into numeric values
df["rating"] = pd.to_numeric(
    df["rating"], errors="coerce"
)

# Select products from different categories
df = df.groupby("category").head(20)

df = df.sample(
    n=min(200, len(df)),
    random_state=42
)

# Save cleaned dataset
output_path = BASE_DIR / "data" / "products.csv"

df.to_csv(output_path, index=False)

print("Preprocessing completed!")
print("Dataset shape:", df.shape)
print("\nCategories:")
print(df["category"].value_counts())
print("\nSaved at:", output_path)