employees = [
    ("E01", "An", [92, 88, 95]),
    ("E02", "Binh", [64, 70, 58]),
    ("E03", "Chi", [78, 82, 80])
]
def rate_employee(avg):
    if avg >= 90:
        return "Xuat Sac"
    elif avg >= 80:
        return "Tot"
    elif avg >= 70:
        return "Dat"
    elif avg >= 60:
        return "Can co gang"
    else:
        return "Khong Dat"
def summary(employees):
    employee_with_avg = []
    for data in employees:
        id,name,scores = data
        avg = sum(scores)/ len(scores)
        rate = rate_employee(avg)
        print(f"ID: {id},NAME: {name},SCORES: {scores},AVG: {avg:.2f},RATE: {rate}")
        employee_with_avg.append((id,name,scores,avg,rate))
    return employee_with_avg
def top_employee(employees):
    return max(employees, key = lambda employee :employee[3])
def bot_employee(employees):
    return min(employees, key = lambda employee :employee[3])
def count_result(employees):
    pass_count = 0
    fail_count = 0
    for data in employees:
        _,_,_,avg,_ = data
        if avg >= 0:
            pass_count += 1
        else:
            fail_count += 1
    return pass_count,fail_count
def avg_team(employees):
    total_scores = 0
    for data in employees:
        _,_,_,avg,_ = data
        total_scores += avg
    team_avg = total_scores / len(employees)
    return team_avg
def sort_employees(employees, reverse=True):
   def top_students(employees):
    result = []
    for data in employees:
        id, name, _, avg, _ = data
        if avg >= 85:
            result.append(data)
    return sorted(result, key=lambda x: x[3], reverse=True)


employee_with_avg = summary(employees)
team_avg =avg_team(employee_with_avg)
highest = top_employee(employees)
lowest =bot_employee(employees)
pass_count,fail_count = count_result(employees)
sort_avg = sort_employees(employees)
highest = top_employee(employee_with_avg)
print(f"Class average score {team_avg:.2f}")
print(f"Highest Avg: {highest}")
print(f"Lowest Avg: {lowest}")
print(f"Pass:{pass_count}|Fail: {fail_count}")
print(sort_avg)