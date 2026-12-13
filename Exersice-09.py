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
        students_with_avg.append((id, name, scores, avg))
    return students_with_avg

    
def avg_class(students):
    total_score = 0
    for _,_, score in students:
        total_score += sum(score)
        avg_total = total_score / len(total_score)

students_with_avg =  report(students)

avg_class(students_with_avg)