def count_words(text):
    return len(text.split())

def reverse_string(text):
    return text[::-1]

def capitalize_words(text):
    return " ".join(word.capitalize() for word in text.split())

def remove_duplicates(words):
    return list(dict.fromkeys(words))

def truncate(text, max_length):
    if len(text) > max_length:
        return text[:max_length]
