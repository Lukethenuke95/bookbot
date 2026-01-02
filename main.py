import sys

def get_book_text(path):
    with open(path) as f:
        return f.read()
    
from stats import word_count, char_count, sort_chars

def main():
    print(sys.argv)

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    book_text = get_book_text(book_path)
    book_word_count = word_count(book_text)
    book_char_count = char_count(book_text)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {book_word_count} total words")
    print("--------- Character Count -------")

    for char in sort_chars(book_char_count):
        character = char["char"]
        if not character.isalpha():
            continue
        print(f"{character}: {char['num']}")

    print("============= END ===============")
    
if __name__ == "__main__":
    main()
