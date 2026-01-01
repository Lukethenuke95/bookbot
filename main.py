def get_book_text(path):
    with open(path) as f:
        return f.read()
from stats import word_count, char_count
def main():
    book_text = get_book_text("books/frankenstein.txt")
    book_word_count = word_count(book_text)
    print(f"Found {book_word_count} total words")
    book_char_count = char_count(book_text)
    print(f"Character count: {book_char_count}")
if __name__ == "__main__":
    main()
