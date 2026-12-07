#!/usr/bin/python3
def func_calculate_total(devices_parameter):
    total_devices = {}
    for key,value in devices_parameter.items():
        temp_total = 0
        for inner_key,inner_value in value.items():
            temp_total = temp_total + inner_value
        total_devices[key] = temp_total

    return total_devices


devices = {
    "SSD1": {"READ": 10, "WRITE": 20},
    "SSD2": {"READ": 30, "WRITE": 40},
    "SSD3": {"READ": 50, "WRITE": 60}
}
calculate_total = func_calculate_total(devices)
print(calculate_total)
