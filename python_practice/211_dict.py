def func_emp_sorted(employees):
    emp_sorted = {}
    for key,value in employees.items():
        if value in emp_sorted.keys():
            emp_sorted[value].append(key)
        else:
            emp_sorted[value] = [key]

    return emp_sorted

employees = {
    "Ravi": "Testing",
    "Priya": "Development",
    "Amit": "Testing",
    "Kiran": "DevOps",
    "Arun": "Development"
}
emp_sorted = func_emp_sorted(employees)
print(emp_sorted)


