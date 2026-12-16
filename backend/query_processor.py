
import re
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "products.csv")

# Extract available brands and categories
brands = df["brand"].dropna().unique().tolist()
categories = df["category"].dropna().unique().tolist()


def process_query(query):

    search_text = query
    filters = []

    # 1. Price range
    price_range = re.search(
        r"between\s+₹?\s*(\d[\d,]*)\s+and\s+₹?\s*(\d[\d,]*)",
        query,
        re.IGNORECASE
    )

    if price_range:

        minimum = float(price_range.group(1).replace(",", ""))
        maximum = float(price_range.group(2).replace(",", ""))

        minimum, maximum = sorted([minimum, maximum])

        filters.append({"price": {"$gte": minimum}})
        filters.append({"price": {"$lte": maximum}})

        search_text = search_text.replace(
            price_range.group(0), ""
        )

    else:

        # 2. Maximum and minimum price
        operators = {
            "under": "$lt",
            "below": "$lt",
            "less than": "$lt",
            "within": "$lte",
            "up to": "$lte",
            "above": "$gt",
            "over": "$gt",
            "more than": "$gt",
            "at least": "$gte"
        }

        pattern = (
            r"\b(under|below|less than|within|up to|"
            r"above|over|more than|at least)"
            r"\s+₹?\s*(\d[\d,]*)"
        )

        for match in re.finditer(
            pattern, query, re.IGNORECASE
        ):

            operator = operators[match.group(1).lower()]
            price = float(match.group(2).replace(",", ""))

            filters.append({
                "price": {operator: price}
            })

            search_text = search_text.replace(
                match.group(0), ""
            )

    # 3. Brand and category matching
    for field, values in [
        ("brand", brands),
        ("category", categories)
    ]:

        matched = []

        for value in sorted(values, key=len, reverse=True):

            if value.lower() == "unknown":
                continue

            pattern = r"(?<!\w)" + re.escape(value) + r"(?!\w)"

            if re.search(pattern, query, re.IGNORECASE):
                matched.append(value)

        if len(matched) == 1:

            filters.append({
                field: {"$eq": matched[0]}
            })

        elif len(matched) > 1:

            filters.append({
                field: {"$in": matched}
            })

    # 4. Combine all conditions
    if len(filters) == 0:
        where_filter = None

    elif len(filters) == 1:
        where_filter = filters[0]

    else:
        where_filter = {"$and": filters}

    search_text = " ".join(search_text.split())

    return search_text or "products", where_filter


if __name__ == "__main__":

    query = input("Enter your query: ")

    text, filters = process_query(query)

    print("\nSemantic query:", text)
    print("Metadata filters:", filters)
