# AI Shopping Assistant

An AI-powered product recommendation system using Retrieval-Augmented Generation (RAG), semantic search, metadata filtering, and rule-based AI guardrails.

## Features

- Natural language product search
- Semantic similarity-based retrieval
- Budget, brand, and category filtering
- Cosine distance-based relevance filtering
- AI-generated product recommendations
- Product links and recommendation reasoning
- Basic prompt injection and unsafe content detection
- Product URL verification
- Interactive Streamlit interface

## Technology Stack

- Python
- Streamlit
- Pandas
- Sentence Transformers (all-MiniLM-L6-v2)
- ChromaDB
- Groq API (GPT-OSS-20B)
- Python-dotenv
- Rule-based guardrails

## System Architecture

User Query → Input Guardrails → Query Processing → Embedding Generation → ChromaDB Retrieval → Relevance Filtering → Context Construction → LLM → Output Guardrails → Final Response

## Dataset

- 200 preprocessed products
- 384-dimensional embeddings
- Top-5 candidate retrieval
- Cosine distance threshold: 0.65
- Source: Flipkart e-commerce sample dataset

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and configure your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

Run the application:

```bash
streamlit run app.py
```

## Example Queries

- Comfortable running shoes
- Asics shoes under 15000
- Footwear between 500 and 2000

## Testing

Basic frontend functional testing covered six scenarios, including metadata filtering, unavailable products, prompt injection detection, Hinglish queries, and empty input handling.

## Limitations

- Uses a static product catalog.
- Does not provide real-time prices or stock availability.
- Rule-based guardrails do not detect every possible unsafe request.
- Generated product prices and brands are not independently validated.

## Future Improvements

- Larger product catalog
- Structured output validation
- Conversation memory
- Real-time product information
## Dataset Attribution

- Dataset: Flipkart Products
- Creator: PromptCloud
- Source: https://www.kaggle.com/datasets/PromptCloudHQ/flipkart-products
- License: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
- Modifications: Data cleaning, column selection, sampling of 200 products, embedding generation and vector indexing.
- The processed dataset and derived catalog data in ChromaDB are distributed under CC BY-SA 4.0.

## Author

Dev Shrivas