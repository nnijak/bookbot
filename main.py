import sys
from stats import count_words
from stats import count_characters
from stats import sorted_list_dict

def get_book_text(filepath):
    with open(filepath) as f:
        book_content = f.read()
    return book_content

def main():
    if len(sys.argv) == 2:
        book = get_book_text(sys.argv[1])
        count = count_words(book)
        print("============ BOOKBOT ============")
        print("Analyzing book found at books/frankenstein.txt...")
        print("----------- Word Count ----------")
        print(f"Found {count} total words")
        print("--------- Character Count -------")
        character_count = count_characters(book)
        sorted_list = sorted_list_dict(character_count)
        for item in sorted_list:
            if item["char"].isalpha():
                print(f"{item["char"]}: {item["num"]}")
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

main()