words = ["apple", "banana", "apple","orange", "banana", "apple", "grape"]
list_word_dict = {}
for word in words:
    if word not in list_word_dict:
        list_word_dict[word] = 1
    else:
        list_word_dict[word] += 1
print(list_word_dict)