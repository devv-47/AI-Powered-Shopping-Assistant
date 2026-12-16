
from search import search_products
from llm import generate_response
from guardrails import validate_input, validate_output


def build_context(results):

    context = ""

    for i, product in enumerate(results["metadatas"][0]):

        context += f"""
Product {i + 1}:
Name: {product['name']}
Brand: {product['brand']}
Category: {product['category']}
Price: Rs. {product['price']}
Description: {results['documents'][0][i]}
URL: {product['url']}
-------------------------
"""

    return context


def rag_response(query):
        # Input Guardrails
    is_valid, message = validate_input(query)

    if not is_valid:
        return message

    # Step 1: Retrieve relevant products
    results = search_products(query)

    # Step 2: Check if products exist
    if not results["ids"][0]:
        return "No relevant products found in our catalog."

    # Step 3: Build product context
    context = build_context(results)

    # Step 4: Construct prompt
    prompt = f"""
You are an AI shopping assistant.

Recommend products using only the provided catalog.

Rules:
- Do not invent products, prices or links.
- Respect the user's budget and requirements.
- If an exact match is unavailable, clearly say so.
- Do not present alternative brands as exact matches.
- Keep the answer concise.

Product Catalog:
{context}

User Query:
{query}

Provide relevant product recommendations with
prices, reasons and product links.
"""

        # Step 5: Generate AI Response
    answer = generate_response(prompt)
    #answer = "Buy shoes at https://example.com/fake-product"

    # Step 6: Extract allowed product URLs
    allowed_urls = [
        product["url"]
        for product in results["metadatas"][0]
    ]

    # Step 7: Output Guardrails
    is_valid, message = validate_output(
        answer, allowed_urls
    )
    print("Output validation:",is_valid)
    print("Validation message:",message)

    if not is_valid:
        return message

    return answer


if __name__ == "__main__":

    query = input("Enter your shopping query: ")

    answer = rag_response(query)

    print("\nAI Recommendation:")
    print(answer)
