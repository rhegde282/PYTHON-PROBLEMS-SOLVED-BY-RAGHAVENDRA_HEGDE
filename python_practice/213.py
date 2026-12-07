
def func_sorted_avg_mark(students):
    average_mark = {}
    for key,value in students.items():
        key_average = sum(value) / len(value)
        average_mark[key] = key_average
    average_mark = dict(sorted(average_mark.items(),key=lambda x:x[1],reverse=True))
    return average_mark


students = {
    "Ravi": [80, 90, 70],
    "Priya": [95, 85, 90],
    "Amit": [60, 70, 80],
    "Kiran": [85, 90, 95]
}
average_mark = func_sorted_avg_mark(students)
print(average_mark)