def func_segregate_student(students):
    segregate_student = {}
    for key,value in students.items():
        if value in segregate_student:
            segregate_student[value].append(key)
        else:
            segregate_student[value] = [key]
    return segregate_student

students = {
    "Ravi": 90,
    "Amit": 80,
    "Priya": 90,
    "Kiran": 70,
    "Arun": 80
}

segregate_student = func_segregate_student(students)
print(segregate_student)
