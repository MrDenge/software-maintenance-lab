from app.text_processor import count_words, reverse_string, capitalize_words, remove_duplicates

def test_count_words():
    assert count_words("hello world") == 2

def test_count_words_empty():
    assert count_words("") == 0

def test_count_words_spaces():
    assert count_words("   ") == 0

def test_reverse_string():
    assert reverse_string("hello") == "olleh"

def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"

def test_remove_duplicates():
    assert remove_duplicates(["a", "b", "a", "c"]) == ["a", "b", "c"]
