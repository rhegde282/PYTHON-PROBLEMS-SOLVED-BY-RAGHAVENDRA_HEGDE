def func_average_calc(resources_parm):
    calculate_average = {}
    for key,value in resources_parm.items():
        temp_dict = {}
        average = sum(value) / len(value)
        if average > 80.0:
                temp_dict["average"] = average
                temp_dict["status"] = "pass"
        else:
                temp_dict["average"] = average
                temp_dict["status"] = "fail"
        calculate_average[key] = temp_dict
    return calculate_average
resources = {
    "CPU": [45, 70, 85, 90],
    "Memory": [30, 50, 40, 65],
    "Disk": [80, 90, 75, 95]
}
average_calc = func_average_calc(resources)
print(average_calc)
