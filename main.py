import string
from typing import List
from collections import Counter

# Texts
TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]
# Users
USERS = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}
DEFAULT_SEPARATOR_LENGTH = 40  # Default output separator length


def show_separator(length: int = DEFAULT_SEPARATOR_LENGTH) -> None:
    """Print a horizontal separator line of the given length."""
    print("-" * length)


def login(user, password) -> bool:
    """Verify user credentials against the USERS dictionary."""
    return user in USERS and USERS[user] == password


def show_bar_chart(words: List[str]) -> None:
    """Print a bar chart of the given words."""
    word_lengths = Counter(len(word.strip(string.punctuation)) for word
                           in words)

    print("LEN|  OCCURRENCES  |NR.")
    show_separator()
    for length in sorted(word_lengths):
        count = word_lengths[length]
        print(f"{length:>3}|{"*" * count:<20}|{count}")


def analyze_text(text_number: str) -> bool:
    """Validate text selection and perform analysis.

    Checks whether the given text number is a valid index. If valid, analyzes
    the corresponding text and prints statistics including:
    - total word count,
    - counts of titlecase, uppercase, and lowercase words,
    - count and sum of numeric strings,
    - a bar chart of word lengths.

    Returns:
        True if the analysis was performed, False otherwise.
    """
    # Text existence verification
    if not text_number.isdigit():
        print("Input must be a number.")
        return False
    elif not (0 <= int(text_number) - 1 < len(TEXTS)):
        print(f"Enter a number btw. 1 and {len(TEXTS)}.")
        return False;

    # Analysis
    words = TEXTS[int(text_number) - 1].split()
    titlecase_words = list(word for word in words if word.istitle())
    uppercase_words = list(word for word in words if word.isupper())
    lowercase_words = list(word for word in words if word.islower())
    numbers = [int(word) for word in words if word.isdigit()]

    print(f"There are {len(words)} words in the selected text.")
    print(f"There are {len(titlecase_words)} titlecase words.")
    print(f"There are {len(uppercase_words)} uppercase words.")
    print(f"There are {len(lowercase_words)} lowercase words.")
    print(f"There are {len(numbers)} numeric strings.")
    print(f"The sum of all numbers is {sum(numbers)}.")
    show_separator()

    show_bar_chart(words)
    return True


def main():
    """Main entry point of the text analysis program.

    Prompts the user to log in, checks for available texts, and lets the user
    choose one for analysis. Terminates if login fails or no texts are
    available.
    """
    # User login
    user = input("Username: ")
    password = input("Password: ")
    show_separator()

    if login(user, password):
        print(f"Welcome to the app, {user}.")
    else:
        print("Unregistered user, terminating the program.")
        return

    number_of_texts = len(TEXTS)
    if number_of_texts:
        print(f"We have {number_of_texts} texts to be analyzed.")
        show_separator()

        # Selecting and performing text analysis
        text_number = input(f"Enter a number btw. 1 and {number_of_texts} to "
                            + "select: ")
        show_separator()
        analyze_text(text_number)
    else:
        print("No texts to analyze.")


if __name__ == "__main__":
    main()
