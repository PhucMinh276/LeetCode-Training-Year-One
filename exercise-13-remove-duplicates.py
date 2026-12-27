numbers = [5, 10, 5, 20, 30, 10, 40, 50, 30, 60]
names = [
    "Alice",
    "Bob",
    "Charlie",
    "alice",
    "David",
    "Bob",
    "Emma",
    "CHARLIE",
    "Frank",
    "alice"
]
def remove_duplicates_number(numbers):
    seen = set()
    for num in numbers:
        if num not in seen:
            seen.add(num)
    return seen
def remove_duplicates_name(names):
    seen = set()
    name_remake_list = []
    for name in names:
        name_remake = name.lower()
        if name_remake not in seen:
            seen.add(name_remake)
            name_remake_list.append(name)
    return name_remake_list


name_remake = remove_duplicates_name(names)
print(name_remake)
num_remake = remove_duplicates_number(numbers)
num_remake_list = list(num_remake)
num_remake_list.sort()
print(num_remake_list)