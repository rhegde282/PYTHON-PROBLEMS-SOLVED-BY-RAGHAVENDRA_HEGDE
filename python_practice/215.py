#!/usr/bin/python3
def func_error_converted(error_logs):
    error_converted_dict = {}
    for item in error_logs:
        ssd,error = item.split()
        if ssd in error_converted_dict:
            error_converted_dict[ssd].append(error)
        else:
            error_converted_dict[ssd] = [error]
    return error_converted_dict

def func_count_freq_error(error_converted):
    count_freq_error_dict = {}
    for key,value in error_converted.items():
        temp_count = {}
        for item in value:
            temp_count[item] = temp_count.get(item,0) + 1
        count_freq_error_dict[key] = temp_count
    return count_freq_error_dict

logs = [
    "nvme0 timeout",
    "nvme1 read_error",
    "nvme0 timeout",
    "nvme1 write_error",
    "nvme0 read_error",
    "nvme1 timeout"
]
error_converted = func_error_converted(logs)
count_freq_error = func_count_freq_error(error_converted)
print(count_freq_error)




