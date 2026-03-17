def count_words(text):
    # TODO: fix edge cases
    return len(text.split())   # убрали проверку на пустую строку

def reverse_string(text):
    return text[::-1]

def capitalize_words(text):
    return " ".join(word.capitalize() for word in text.split())

def remove_duplicates(words):
    return list(dict.fromkeys(words))

def truncate(text, max_length):
    # незаконченная функция
    if len(text) > max_length:
        return text[:max_length]
    # забыли написать else — вернёт None
