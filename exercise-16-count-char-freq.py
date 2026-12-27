text = "Data Engineering"
def count_char_frequency(text):
    char_dict = {}
    for char in text.lower():
        if char == " ":
            continue
        char_dict[char] = char_dict.get(char,0) + 1
    return char_dict
char_count = count_char_frequency(text)
print(char_count)