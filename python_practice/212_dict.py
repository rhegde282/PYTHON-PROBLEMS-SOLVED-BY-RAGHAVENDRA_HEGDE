def find_max_min(students):
    max_min_dict = {}
    for key,value in students.items():
        temp_dict = {}
        max_mark = max(value)
        min_mark = min(value)
        temp_dict["max_mark"] = max_mark
        temp_dict["min_mark"] = min_mark
        max_min_dict[key] = temp_dict
    return max_min_dict

students = {
    "Ravi": [80, 90, 70],
    "Priya": [95, 85, 90],
    "Amit": [60, 70, 80]
 }
max_min_dict = find_max_min(students)
print(max_min_dict)