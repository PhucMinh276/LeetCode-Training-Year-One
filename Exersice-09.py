students = [
    ("S001","Alice",[85,90,78]),
    ("S002","Bob",[70,65,80]),
    ("S003","Charlie",[95,92,98])]
def grade_student(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    elif avg < 60:
        return "F"

def report(students):
    students_with_avg = []
    for student in students:
        id, name, scores = student 
        avg = sum(scores) / len(scores)
        grade = grade_student(avg)
        print(f"{id} , {name} , {avg:.2f}, {grade}")
        students_with_avg.append((id, name, scores, avg, grade))
    return students_with_avg

    
def avg_class(students):
    total_score = 0
    for student in students:
        _,_,_,avg,_ = student
        total_score += avg
    class_avg = total_score / len(students)
    return class_avg
def highest_avg(students):
    return max(students, key = lambda student: student[3])
def lowest_avg(students):
    return min(students, key = lambda student : student[3])
def count_pass_fail(students):
    pass_count = 0 
    fail_count = 0
    for student in students:
        _,_,_, avg,_ = student
        if avg >= 60:
            pass_count += 1
        else:
            fail_count += 1
    return pass_count,fail_count


students_with_avg =  report(students)
class_avg = avg_class(students_with_avg)
print(f"Class average score {class_avg:.2f}")
highest = highest_avg(students_with_avg)
lowest = lowest_avg(students_with_avg)
print(f"Highest Avg: {highest}")
print(f"Lowest Avg: {lowest}")
pass_count, fail_count  = count_pass_fail(students_with_avg)

print(f"Passed : {pass_count}| Failed: {fail_count}")