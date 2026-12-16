import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "flipkart_com-ecommerce_sample.csv"


def load_products():
    df = pd.read_csv(DATA_PATH)
    return df


if __name__ == "__main__":

    df = load_products()

    print("Dataset shape:", df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 products:")
    print(df["product_name"].head())

    print("\nMissing values:")
    print(df.isnull().sum())