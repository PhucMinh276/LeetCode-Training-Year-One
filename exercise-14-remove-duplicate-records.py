students = [
    ("S001", "Alice", 85),
    ("S002", "Bob", 90),
    ("S003", "Charlie", 78),
    ("S001", "Phuc", 85),
    ("S004", "David", 92),
    ("S002", "Bob", 90),
    ("S005", "Emma", 88),
    ("S003", "Charlie", 78),
    ("S006", "Frank", 75)]
def remove_duplicate_student_data(students):
    seen = set()
    student_dup_list = []
    for data in students:
        student_id,_,_ = data
        if student_id not in seen:
            seen.add(student_id)
            student_dup_list.append(data)
    return student_dup_list
data_remake =  remove_duplicate_student_data(students)
print(data_remake)