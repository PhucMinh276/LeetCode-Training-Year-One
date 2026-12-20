numbers = [10, -5, 0, 20, -8, 0, 15, -3, 7, 0]
def count_num(numbers):
    positive_num_count = 0
    negative_num_count = 0
    zero_count = 0
    total = 0
    for num in numbers:
        if num >0:
            positive_num_count += 1
        elif num < 0:
            negative_num_count +=1
        else:
            zero_count += 1 
    total = len(numbers)
    return positive_num_count,negative_num_count,zero_count,total

pos,neg,zero,total = count_num(numbers)

print("Positive Number:",pos)
print("Negative Number:",neg)
print("Zero Number:",zero)
print("Total Number",total)