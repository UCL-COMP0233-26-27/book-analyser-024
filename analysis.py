import re

def read_book(file_path:str) -> str:
    book = ""
    with open(file_path) as f:
        read_data = f.read()
        book = book + read_data
    return book

def extract_words(text:str) -> list[str]:
    result = re.split(r'\W+', text)
    return result

def score_word(words:str) -> int:
    score = 0
    x = re.sub("[aoeui]", "", words)
    pass

def plot_scores(scores: list[int]):
    pass