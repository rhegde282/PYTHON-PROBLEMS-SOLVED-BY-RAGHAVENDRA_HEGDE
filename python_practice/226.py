def func_ssd_sorted(devices_param):
    ssd_sorted_dict = {}
    for key,value in devices_param.items():
        for item in value:
            if item not in ssd_sorted_dict:
                ssd_sorted_dict[item] = [key]
            else:
                ssd_sorted_dict[item].append(key)
    return ssd_sorted_dict

devices = {
    "SSD1": ["READ", "WRITE"],
    "SSD2": ["READ", "TIMEOUT"],
    "SSD3": ["WRITE", "TIMEOUT"]
}
ssd_sorted = func_ssd_sorted(devices)
print(ssd_sorted)
