def func_count_num_error(find_logs):
    find_error = {}
    for item in find_logs:
        if "error" in item:
         item = item.split()
         ssd_name = item[0]
         find_error[ssd_name] = find_error.get(ssd_name,0) + 1
    return find_error

logs = [
    "nvme0 timeout",
    "nvme1 read_error",
    "nvme0 timeout",
    "nvme1 write_error",
    "nvme0 read_error",
    "nvme1 timeout"
]
count_num_error = func_count_num_error(logs)
print(count_num_error)