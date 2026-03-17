def count_words(text):
    if not text or not text.strip():
        return 0
    return len(text.strip().split())

def reverse_string(text):
    return text[::-1]

def capitalize_words(text):
    return " ".join(word.capitalize() for word in text.split())

def remove_duplicates(words):
    return list(dict.fromkeys(words))
