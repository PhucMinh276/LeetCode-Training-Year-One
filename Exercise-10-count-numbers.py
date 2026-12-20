numbers = []
def count_num(numbers):
    positive_num_count = 0
    negative_num_count = 0
    zero_count = 0
    total = len(numbers)
    for num in numbers:
        if num >0:
            positive_num_count += 1
        elif num < 0:
            negative_num_count +=1
        else:
            zero_count += 1 
    pos_percent = positive_num_count / total if total > 0 else 0.0
    return positive_num_count,negative_num_count,zero_count,total, pos_percent


pos,neg,zero,total,percent = count_num(numbers)

print("Positive Number:",pos)
print("Negative Number:",neg)
print("Zero Number:",zero)
print("Total Number",total)
print("Pos Percent",percent)
