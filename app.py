import streamlit as st
from main import stream_query

# ==========================================
# STREAMLIT PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Agentic AI Assistant",
    page_icon="🤖",
    layout="centered"
)
st.title("🤖 Agentic AI Assistant")
st.markdown("Search + Weather AI Agent using LangChain (via OpenRouter)")

# ==========================================
# UI INPUT
# ==========================================
user_query = st.text_input(
    "Enter your query:",
    placeholder="Example: Find the capital of India and current weather"
)

# ==========================================
# RUN AGENT
# ==========================================
if st.button("Run Agent"):
    if user_query:
        st.markdown("## Response")
        try:
            st.write_stream(stream_query(user_query))
            st.success("Done")
        except Exception as e:
            st.error(f"Error: {str(e)}")
    else:
        st.warning("Please enter a query")