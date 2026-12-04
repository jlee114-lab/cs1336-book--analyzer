# Book Analyzer - CS-1336 Class Project

Class project for CS-1336-030 (zyBooks 40.4 Project), Angelo State University.

The program is a menu-driven library manager that downloads public-domain books from
Project Gutenberg, cleans the text, and shows word statistics.

## Files

- `main.py` - the program
- `EN-Stopwords.txt` - English stop word list used when filtering words

## How to run

```
pip install requests
python3 main.py
```

Menu:

1. Add New Book
2. Remove Book
3. Update Book URL
4. Analyze a Book (top 10 words with a text bar chart)
5. Exit
6. Book Statistics (extra credit)
7. Search a Word in a Book (extra credit)

## Extra credit

- Fixed the bug in `clean_text` (line 56 in the starter code: `text.lower()` -> `raw_text.lower()`).
- Added option 6 (total / unique words, average word length, longest word).
- Added option 7 (count occurrences of a word in a book).
- `fetch_book` handles network errors and `load_stop_words` reads `EN-Stopwords.txt`.
