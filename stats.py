def count_words(book_text):
    count_of_words = 0
    splitted_words = book_text.split()
    for _ in splitted_words:
        count_of_words += 1
    return count_of_words

def count_characters(book_text):
    book_text = book_text.lower()
    char_dict = {}
    for char in book_text:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def sort_on(items):
    return items["num"]

def sorted_list_dict(char_dict):
    sorted_list = []
    for char in char_dict:
        new_dict = {}
        new_dict["char"] = char
        new_dict["num"] = char_dict[char]
        sorted_list.append(new_dict)
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list