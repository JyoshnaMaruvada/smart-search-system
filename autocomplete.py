def autocomplete(prefix, queries, n=5):
    prefix = prefix.lower()
    suggestions = [q for q in queries if q.startswith(prefix)]
    return suggestions[:n]