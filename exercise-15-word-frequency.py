words = ["Apple", "apple", "APPLE", "Banana", "banana"]
list_word_dict = {}
for word in words:
    if word not in list_word_dict:
        list_word_dict[word] = 1
    else:
        list_word_dict[word] += 1
def fruit_count(words):
    word_dict = {}
    for word in words:
        fruit_remake = word.lower()
        if fruit_remake  in word_dict:
            word_dict[fruit_remake] += 1
        else:
            word_dict[fruit_remake] = 1
    return word_dict

fruit_remake = fruit_count(words)
print(fruit_remake)