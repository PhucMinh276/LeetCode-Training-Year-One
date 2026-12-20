students =  [
    ("S001", "Alice",   [85, 90, 78]),
    ("S002", "Bob",     [70, 65, 80]),
    ("S003", "Charlie", [95, 92, 98]),
    ("S004", "David",   [55, 60, 50]),
    ("S005", "Emma",    [88, 88, 88]),
    ("S006", "Frank",   [60, 60, 60]),
    ("S007", "Grace",   [100, 95, 90]),
    ("S008", "Henry",   [45, 55, 65]),
    ("S009", "Isabella",[78, 85, 82]),
    ("S010", "Jack",    [92, 75, 88]),
    ("S011", "Kevin",   [30, 40, 35]),
    ("S012", "Lily",    [82, 82, 82]),
    ("S013", "Michael", [67, 72, 69]),
    ("S014", "Nora",    [90, 90, 90]),
    ("S015", "Oliver",  [50, 50, 50]),
    ("S016", "Sophia",  [100, 100, 100]),
    ("S017", "Thomas",  [0, 80, 70]),
    ("S018", "Victoria",[75, 75, 75]),
    ("S019", "William", [65, 95, 85]),
    ("S020", "Zoe",     [85, 95, 95])]
students_test_sample = [
    ("S001", "Alice", [85, 90, 78]),
    ("S002", "Bob", [70, 65, 80]),
    ("S001", "Alice Smith", [95, 95, 95]),
    ("S003", "", [80, 80, 80]),
    ("S004", "David", [55, 60]),
    ("S005", "Emma", [88, 88, 88]),
    ("S006", "Frank", [60, 60, 105]),
    ("S007", "Grace", [100, 95, 90]),
    ("S008", "Phuc", [15,20,"b"])]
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

def subject_stat(students):
    math_array = [ s[2][0] for s in students ]
    programming_array = [ s[2][1] for s in students ]
    data_base_array = [ s[2][2] for s in students ]
    math_avg = sum(math_array) / len(students)
    programming_avg = sum(programming_array) / len(students)
    data_base_avg = sum(data_base_array) / len(students)
    max_avg = max([math_avg,programming_avg,data_base_avg])
    return math_avg, programming_avg, data_base_avg,max_avg
    
    
    # math_total = 0 
    # programming_total = 0
    # data_base_total = 0
    # for student in students:
    #     _,_,scores,_,_ = student 
    #     math_total += scores[0]
    #     programming_total += scores[1]
    #     data_base_total += scores[2]
    # math_avg = math_total / len(students)
    # programming_avg = programming_total / len(students)
    # data_base_avg = data_base_total / len(students)
    # return math_avg, programming_avg, data_base_avg


def validate_data(students_test_sample):
    valid_students = []
    rejected_students = []
    seen_ids = set()
    for student in students_test_sample:
        student_id,name,scores = student
        #check duplicate
        if student_id in seen_ids:
            rejected_students.append((student, "Duplicated student ID"))
            continue
        seen_ids.add(student_id)
        #check empty Name
        if not name or not name.strip():
            rejected_students.append((student,"Empty Name"))
            continue
        if not student_id or not student_id.strip():
            rejected_students.append((student,"Empty ID"))
            continue
        if len(scores) != 3:
            rejected_students.append((student,"Not enough scores"))
            continue
        #check score in range 0,100
        if any(not isinstance(s, (int,float)) or not 0<= s <= 100 for s in scores) :
            rejected_students.append((student, "Score not in range 0,100"))
            continue
        valid_students.append(student)
        
    return valid_students, rejected_students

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

#Task 4 - Subject average
math_avg,programming_avg,data_base_avg,max_avg = subject_stat(students_with_avg)
print(f"Math Avg:{math_avg:.2f}, Programming Avg:{programming_avg:.2f},Data Base Avg:{data_base_avg},Max Avg:{max_avg}")
#Task 5
valid_student,rejected_student = validate_data(students_test_sample)
print(valid_student,rejected_student)