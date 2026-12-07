def func_read_write(day1_param,day2_param):
    merged_dict = {}
    for key,value in day1_param.items():
        temp = {}
        for inner_key,inner_value in value.items():
            temp[inner_key] = temp.get(inner_key,0) + 1
        merged_dict[key] = temp

    for key, value in day2_param.items():
        temp = {}
        for inner_key, inner_value in value.items():
            temp[inner_key] = temp.get(inner_key, 0) + 1
        merged_dict[key] = temp

    return merged_dict


day1 = {
    "SSD1": {"READ": 10, "WRITE": 20},
    "SSD2": {"READ": 30, "WRITE": 40}
}
day2 = {
    "SSD1": {"READ": 15, "WRITE": 25},
    "SSD2": {"READ": 35, "WRITE": 45},
    "SSD3": {"READ": 50, "WRITE": 60}
}
ssd_read_write = func_read_write(day1,day2)
print(ssd_read_write)