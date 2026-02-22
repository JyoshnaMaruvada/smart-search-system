from preprocess import load_and_clean_data
from autocomplete import autocomplete
from difflib import get_close_matches

# Load data
df = load_and_clean_data("jobs_dataset.csv")
queries = df['search_query'].dropna().tolist()

# Did you mean function
def did_you_mean(user_input, queries):
    matches = get_close_matches(user_input.lower(), queries, n=1, cutoff=0.5)
    return matches[0] if matches else None

# Main loop
while True:
    user_input = input("\nEnter search query: ")

    if user_input.lower() == 'exit':
        break

    # Get correction
    correction = did_you_mean(user_input, queries)

    # 🔥 ONLY OUTPUT THIS
    if correction and correction.lower() != user_input.lower():
        print("Did you mean:", correction.title())