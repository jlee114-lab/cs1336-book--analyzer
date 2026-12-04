"""
Concepts We Are Practicing:
- Functions
- Loops and Menu-Driven Programs
- Lists and Data Filtering
- Dictionaries
- Counter (from collections)

Modules and Libraries:
- API Requests (requests)
- Text Processing (re - regular expressions)
"""

"""
Author: Jieun Lee
GitHub Link: https://github.com/jlee114-lab/cs1336-book--analyzer
Project: Book Analyzer (CS I Project)
Extra credit: I have fixed the bug in line no: 56 (changed text.lower() to raw_text.lower() in clean_text), and
              I implemented new features:
              - if choice == '6', show detailed book statistics (total words, unique words, average word length, longest word)
              - if choice == '7', search how many times a specific word appears in a book
"""

import requests
import re
from collections import Counter


# -----------------------------
# INITIAL DATA
# -----------------------------

my_library = {
    "moby dick": "https://www.gutenberg.org/files/2701/2701-0.txt"
}

# TODO 3: Read stop words from a file instead; this file "EN-Stopwords" contains thousands stop words(2 points)
def load_stop_words(filename="EN-Stopwords.txt"):
    """Load stop words from a text file into a set."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        print(f"Warning: '{filename}' not found. Using default stop words.")
        return {"the", "and", "to", "of", "in", "i", "a", "it", "that", "was"}

STOP_WORDS = load_stop_words()


# -----------------------------
# FETCH BOOK
# -----------------------------
def fetch_book(url):
    """Download text from a URL."""
    # TODO 4: Handle exceptions (network errors, invalid URLs, etc.) (1 point)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error occurred: {e}")
        return None


# -----------------------------
# CLEAN TEXT
# -----------------------------
def clean_text(raw_text):
    """Lowercase text and remove punctuation."""
    # Bug fixed: changed 'text.lower()' to 'raw_text.lower()'
    return re.findall(r'\b[a-z]{3,}\b', raw_text.lower())


# -----------------------------
# ANALYZE TEXT
# -----------------------------
def analyze_text(words):
    """Remove stop words and count frequencies."""
    filtered_words = []
    for w in words:
        if w not in STOP_WORDS and len(w) > 2:   # checking len(w) > 2 to remove tiny words (is, to, at)
            filtered_words.append(w)

    return Counter(filtered_words).most_common(10)


# -----------------------------
# VISUALIZATION (BAR CHART)
# -----------------------------
# TODO 5: Implement the following function (2 points)
def plot_results(stats, title):
    """Create a bar chart of word frequencies."""
    if not stats:
        print("No words to display.")
        return

    print(f"--- Top 10 Words in {title} ---")
    max_count = stats[0][1]
    max_bar_width = 40

    for word, count in stats:
        bar_len = int((count / max_count) * max_bar_width) if max_count > 0 else 0
        bar = "█" * max(1, bar_len)
        print(f"{word} | {bar} ({count})")


# -----------------------------
# EXTRA CREDIT FEATURES
# -----------------------------
def show_book_statistics(words, title):
    """Show overall word statistics for a book."""
    if not words:
        print("No words found in this book.")
        return

    total_words = len(words)
    unique_words = len(set(words))
    avg_length = sum(len(w) for w in words) / total_words
    longest_word = max(words, key=len)

    print(f"\n--- Book Statistics for '{title}' ---")
    print(f"Total words (3+ letters): {total_words:,}")
    print(f"Unique words: {unique_words:,}")
    print(f"Average word length: {avg_length:.2f} characters")
    print(f"Longest word: '{longest_word}' ({len(longest_word)} characters)")


def search_word_in_book(words, title, target_word):
    """Count occurrences of a specific word in a book."""
    target = target_word.strip().lower()
    if not target:
        print("Error: Search word cannot be empty.")
        return

    count = words.count(target)
    print(f"The word '{target}' appears {count:,} time(s) in '{title}'.")


def find_book_key(name_input):
    """Find matching book key in my_library (case-insensitive)."""
    cleaned = name_input.strip().lower()
    for k in my_library:
        if k.lower() == cleaned:
            return k
    return None


# -----------------------------
# MENU SYSTEM
# -----------------------------
def main():
    while True:
        print("\n--- LIBRARY MANAGER ---")
        print(f"Current Books: {list(my_library.keys())}")
        print("1. Add New Book")
        print("2. Remove Book")
        print("3. Update Book URL")
        print("4. Analyze a Book")
        print("5. Exit")
        print("6. Book Statistics (Extra Credit)")
        print("7. Search a Word in a Book (Extra Credit)")

        choice = input("\nSelect (1-7): ").strip()

        if choice == '1':
            # Add new books to the dictionary (use this website: https://www.gutenberg.org/browse/scores/top)
            # TODO 1.1: Normalize input by removing extra spaces and ignoring case.
            name = input("Enter Book Title: ").strip()
            url = input("Enter Gutenberg .txt URL: ").strip()

            # TODO 1.2: Validate that the Book title or URL is not empty (1 point)
            if not name or not url:
                print("Error: Book title or URL cannot be empty.")
                continue

            # TODO 1.3: Prevent duplicate book names (1 point)
            if find_book_key(name):
                print(f"Error: '{name}' already exists in the library.")
                continue

            my_library[name] = url
            print(f"'{name}' added.")

        elif choice == '2':
            # Remove books from the dictionary
            name_input = input("Enter title to remove: ")

            # TODO 2: Handle missing books—check if the title exists before trying to delete it.(2 points)
            target_key = find_book_key(name_input)

            if target_key:
                del my_library[target_key]
                print(f"'{target_key}' removed.")
            else:
                print("Book not found.")

        elif choice == '3':
            # UPDATE OPERATION
            name_input = input("Enter the book title to update: ")
            target_key = find_book_key(name_input)

            if target_key:
                print(f"Current URL: {my_library[target_key]}")
                new_url = input("Enter new URL: ").strip()
                if new_url == "":
                    print("Invalid URL. Update cancelled.")
                else:
                    my_library[target_key] = new_url
                    print(f"'{target_key}' updated successfully.")
            else:
                print("Book not found.")

        elif choice == '4':
            name_input = input("Which book to analyze? ")
            target_key = find_book_key(name_input)

            if target_key:
                url = my_library[target_key]
                print(f"Fetching and analyzing '{target_key}'...")
                raw_text = fetch_book(url)

                if raw_text:
                    words = clean_text(raw_text)
                    stats = analyze_text(words)
                    plot_results(stats, target_key)
            else:
                print("Error: Book not found.")

        elif choice == '5':
            print("Goodbye!")
            break

        elif choice == '6':
            name_input = input("Which book do you want statistics for? ")
            target_key = find_book_key(name_input)

            if target_key:
                url = my_library[target_key]
                print(f"Fetching '{target_key}' for statistics...")
                raw_text = fetch_book(url)

                if raw_text:
                    words = clean_text(raw_text)
                    show_book_statistics(words, target_key)
            else:
                print("Error: Book not found.")

        elif choice == '7':
            name_input = input("Which book do you want to search in? ")
            target_key = find_book_key(name_input)

            if target_key:
                search_word = input("Enter word to search: ")
                url = my_library[target_key]
                print(f"Fetching '{target_key}'...")
                raw_text = fetch_book(url)

                if raw_text:
                    words = clean_text(raw_text)
                    search_word_in_book(words, target_key, search_word)
            else:
                print("Error: Book not found.")

        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
