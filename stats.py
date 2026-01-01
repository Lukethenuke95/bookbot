def word_count(text):
    words = text.split()
    return len(words)
def char_count(text):
    chars_dict = {}
    for char in text:
        char = char.lower()
        chars_dict[char] = chars_dict.get(char, 0) + 1
    return chars_dict
    
