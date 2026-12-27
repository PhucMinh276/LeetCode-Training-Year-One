numbers = [5, 10, 5, 20, 30, 10, 40, 50, 30, 60]
def remove_duplicates(numbers):
    seen = set()
    for num in numbers:
        if num not in seen:
            seen.add(num)
    return seen
num_remake = remove_duplicates(numbers)
num_remake_list = list(num_remake)
num_remake_list.sort()
print(num_remake_list)