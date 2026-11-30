
import string
import matplotlib.pyplot as plt


def read_book(file_path: str) -> str:
    """
    Read the contents of a book from a file.

    Args:
        file_path: Path to the book file.

    Returns:
        The text contained in the book.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text


def extract_words(text: str) -> list[str]:
    """
    Extract individual words from the book text.

    Args:
        text: The full text of the book.

    Returns:
        A list of words.
    """
    text = text.lower()

    # Replace punctuation with spaces
    translation_table = str.maketrans(
        string.punctuation,
        " " * len(string.punctuation)
    )

    text = text.translate(translation_table)

    # Split the text into words
    words = text.split()

    # Keep alphabetic words only
    words = [word for word in words if word.isalpha()]

    return words


def score_word(word: str) -> int:
    """
    Calculate the score of a word.

    Vowels (a, e, i, o, u) score 0.
    Consonants score according to their alphabetical position.
    """
    vowels = "aeiou"
    score = 0

    for letter in word.lower():
        if letter not in vowels and letter in string.ascii_lowercase:
            score += ord(letter) - ord("a") + 1

    return score


def plot_scores(scores: list[int]) -> None:
    """
    Plot a histogram showing the frequency of word scores.

    Args:
        scores: A list of word scores.
    """
    if not scores:
        raise ValueError("The scores list cannot be empty.")

    plt.hist(
        scores,
        bins=range(min(scores), max(scores) + 2),
        edgecolor="black"
    )

    plt.xlabel("Score")
    plt.ylabel("Frequency")
    plt.title("Book Word Score Analysis")
    plt.xticks(range(min(scores), max(scores) + 1))

    plt.show()


def analyse_book(file_path: str) -> None:
    """
    Analyse a book and plot the distribution of word scores.
    """
    text = read_book(file_path)

    words = extract_words(text)

    scores = [score_word(word) for word in words]

    plot_scores(scores)
