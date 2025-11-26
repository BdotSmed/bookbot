import sys
from stats import *


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

def main():
    path = sys.argv[1]
    book = get_book_text(path)
    words = count_words(book)
    letters = count_letters(book)
    sorted_dict = sort_dict(letters)
        

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    for letter in sorted_dict:
        if not letter["char"].isalpha():
            continue
        print(f"{letter["char"]}: {letter["value"]}")
    print("============= END ===============")
    

def get_book_text(book):
    with open(book, "r") as book_object:
        return book_object.read()


main()