def count_words(book):
    words = book.split()
    return len(words)


def count_letters(word):
    sorted_list = {}
    for letter in word:
        lowered = letter.lower()
        if lowered in sorted_list:
            sorted_list[lowered] += 1
        else:
            sorted_list[lowered] = 1
    return sorted_list

def sort_on(dict):
    return dict["value"]

def sort_dict(book):
    sorted_list = []
    for key in book:
        sorted_list.append({"char": key, "value": book[key]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list






