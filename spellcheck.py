from difflib import get_close_matches

def build_vocab(queries):
    vocab = set()
    for q in queries:
        for word in q.split():
            vocab.add(word)
    return vocab

def spell_correct(word, vocab):
    return get_close_matches(word.lower(), vocab, n=3, cutoff=0.6)