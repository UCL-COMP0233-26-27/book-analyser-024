
from book_analyser import (
    read_book,
    extract_words,
    score_word,
)


def test_score_word():
    assert score_word("bed") == 6
    assert score_word("bob") == 4
    assert score_word("aeiou") == 0


def test_score_word_uppercase():
    assert score_word("BED") == 6


def test_extract_words():
    assert extract_words("Hello, World!") == ["hello", "world"]


def test_extract_words_repeated():
    assert extract_words("book book cat") == [
        "book", "book", "cat"
    ]
