
import streamlit as st

st.set_page_config(
    page_title="Business Research Agent",
    page_icon="🔎",
    layout="wide"
)

st.title("AI Business Research Agent")

st.write(
    "Generate evidence-based business "
    "and market research reports."
)

research_topic = st.text_area(
    "Enter your research topic",
    placeholder=(
        "Example: Market potential of AI "
        "customer support platforms in India"
    )
)

research_depth = st.selectbox(
    "Research depth",
    ["Quick", "Standard", "Comprehensive"]
)

if st.button("Start Research"):
    if not research_topic.strip():
        st.warning("Please enter a research topic.")
    else:
        st.info(
            f"Research request received: {research_topic}"
        )
        st.write(f"Research depth: {research_depth}")
