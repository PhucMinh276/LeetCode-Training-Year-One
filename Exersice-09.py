students = [("S001","Alice",[85,90,78]),
    ("S002","Bob",[70,65,80]),
    ("S003","Charlie",[95,92,98])]

def grade_students(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

def report(students):
    student_with_avg = []
    for data in students:
        student_id, name, scores = data
        avg = sum(scores) / len(scores)
        grade = grade_students(avg)
        print(f"{student_id} , {name} , {avg:.2f}, {grade}")
        student_with_avg.append((student_id,name,scores,avg,grade))
    return student_with_avg

def avg_class(students):
    total_class = 0 
    for data in students :
        _,_,_,avg,_ = data
        total_class += avg
    class_avg = total_class / len(students)
    return class_avg

def highest_avg(students):
    return max(students, key = lambda student : student[3])

def lowest_avg(students):
    return min(students, key = lambda student : student[3])

def count_pass_fail(students):
    pass_count = 0
    fail_count = 0
    for data in students :
        _,_,_,avg,_ = data
        if avg >= 60:
            pass_count += 1
        else:
            fail_count += 1
    return pass_count, fail_count

def sort_students(students):
   return sorted(students, key=lambda x: x[3], reverse=True)






#task 1 - student report
students_with_avg =  report(students)

#Task 2 – Class Statistics
class_avg = avg_class(students_with_avg)
#Task 2.1 – Class Average
print(f"Class average score {class_avg:.2f}") 

#Task 2.2 - Student with highest average
highest = highest_avg(students_with_avg)
print(f"Highest Avg: {highest}")
#Task 2.3 - Student with lowest average
lowest = lowest_avg(students_with_avg)
print(f"Lowest Avg: {lowest}")

#Task 2.4 - Count Pass and Fail
pass_count,fail_count  = count_pass_fail(students_with_avg)
print(f"Pass:{pass_count}|Fail: {fail_count}")
#Task 3 - Sort average
sort_avg = sort_students(students_with_avg)
print(sort_avg)