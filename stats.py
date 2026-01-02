def word_count(text):
    words = text.split()
    return len(words)

def char_count(text):
    chars_dict = {}
    for char in text:
        char = char.lower()
        chars_dict[char] = chars_dict.get(char, 0) + 1
    return chars_dict

def sort_on(d):
    return d["num"]

def sort_chars(char_dict):
    chars = []
    for char, count in char_dict.items():
        chars.append({"char": char, "num": count})
    chars.sort(reverse=True, key=sort_on)
    return chars
