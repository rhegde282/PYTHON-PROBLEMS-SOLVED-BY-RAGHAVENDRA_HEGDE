employees = {
    "Ravi": {"dept": "Testing", "salary": 90000},
    "Amit": {"dept": "Development", "salary": 120000},
    "Priya": {"dept": "Testing", "salary": 100000},
    "Kiran": {"dept": "Development", "salary": 110000}
}
department_salary_calc = {}
for key,value in employees.items():
    department = value["dept"]
    salary = value["salary"]
    if department in department_salary_calc:
        department_salary_calc[department] = department_salary_calc[department] + salary
    else:
        department_salary_calc[department] = salary

print(department_salary_calc)

