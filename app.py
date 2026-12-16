import streamlit as st
import sys
from pathlib import Path

# Connect frontend with backend
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "backend"))

from rag import rag_response

# Page configuration
st.set_page_config(
    page_title="AI Shopping Assistant",
    page_icon="🛍️",
    layout="centered"
)

# Header
st.title("🛍️ AI Shopping Assistant")

st.caption(
    "Smart Product Recommendations | RAG | AI Guardrails"
)

st.divider()

# Sidebar
with st.sidebar:
    st.header("About")
    st.write(
        "An AI-powered shopping assistant that finds "
        "relevant products based on your requirements."
    )

    st.subheader("Features")
    st.write("🔍 Semantic Search")
    st.write("💰 Budget Filtering")
    st.write("🏷️ Brand & Category Filtering")
    st.write("🛡️ AI Guardrails")

    st.divider()

    st.subheader("Example Queries")
    st.write("• Comfortable running shoes")
    st.write("• Asics shoes under 15000")
    st.write("• Footwear between 500 and 2000")

# User input
query = st.text_input(
    "What are you looking for?",
    placeholder="Suggest running shoes under 1500"
)

# Search button
if st.button("Search Products", type="primary"):

    if not query.strip():
        st.warning("Please enter a shopping query.")

    else:
        with st.spinner("Finding relevant products..."):
            try:
                response = rag_response(query)

                st.subheader("Search Results")
                st.markdown(response)

            except Exception:
                st.error("Something went wrong. Please try again.")

st.divider()

st.caption("Powered by RAG, ChromaDB and AI Guardrails")
