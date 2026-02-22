import streamlit as st
from preprocess import load_and_clean_data
from difflib import get_close_matches

# Load data
df = load_and_clean_data("jobs_dataset.csv")
queries = df['search_query'].dropna().tolist()

# Did you mean function
def did_you_mean(user_input, queries):
    matches = get_close_matches(user_input.lower(), queries, n=1, cutoff=0.5)
    return matches[0] if matches else None

# ---------------- UI ----------------
st.set_page_config(page_title="Smart Search System")

st.title("🔍 Intelligent Search System")

# Search box
user_input = st.text_input("Search here...")

# Show result
if user_input:
    correction = did_you_mean(user_input, queries)

    if correction and correction.lower() != user_input.lower():
        st.markdown(f"**Did you mean:** {correction.title()}")