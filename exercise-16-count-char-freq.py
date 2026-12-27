text = "data engineering"
def count_char_frequency(text):
    char_dict = {}
    for char in text:
        if char == " ":
            continue
        s = str(char)
        if s in char_dict:
            char_dict[s] += 1
        else:
            char_dict[s] = 1
    return char_dict
char_count = count_char_frequency(text)
print(char_count)