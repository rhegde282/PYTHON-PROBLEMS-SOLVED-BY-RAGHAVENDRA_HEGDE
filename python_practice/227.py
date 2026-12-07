def func_count_error(logs_param):
    count_error_dict = {}
    for item in logs_param:
       if "ERROR" in item:
          time,error,err_type = item.split()
          count_error_dict[err_type] = count_error_dict.get(err_type,0) + 1
    return count_error_dict

logs = [
    "10:00 ERROR timeout",
    "10:01 INFO initialized",
    "10:02 ERROR read_failure",
    "10:03 WARNING temperature",
    "10:04 ERROR timeout",
    "10:05 ERROR read_failure",
    "10:06 ERROR timeout"
]
count_error = func_count_error(logs)
print(count_error)