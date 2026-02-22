def display_results(user_input, suggestions, vocab, spell_correct_func):
    print("\nUser Input:", user_input)

    if suggestions:
        print("\nAuto-complete Suggestions:")
        for s in suggestions:
            print("-", s)
    else:
        print("\nNo direct matches found.")

    print("\nSpell Correction:")
    for word in user_input.split():
        corrected = spell_correct_func(word, vocab)
        if corrected:
            print(f"{word} → {corrected}")