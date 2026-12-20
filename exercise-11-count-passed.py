students = [
    ("Alice", 85),
    ("Bob", 45),
    ("Charlie", 72),
    ("David", 55),
    ("Emma", 90),
    ("Frank", 60),
    ("Grace", 38),
    ("Henry", 78)
]
def count_pass(students):
    pass_count = 0
    fail_count = 0
    pass_student = []
    student_num = len(students)
    for name, score in students:
        if score >= 60:
            pass_count += 1
            pass_student.append(name)
        else:
            fail_count += 1
    pass_rate = ((pass_count / student_num) * 100) if student_num > 0 else 0
    return pass_count,fail_count,pass_rate,pass_student
passed,failed,rate,name = count_pass(students)
print("Passed:",passed)
print("Failed:",failed)
print(f"Pass rate:{rate}%")
print("Passed students",name)
