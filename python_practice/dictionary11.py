#!/usr/bin/python3

def findout_elements(devices):
    for key,value in devices.items():
        if key == "SSD2":
            for key1,value1 in value.items():
                if key1 == "READ":
                   pass
        if key == "SSD1":
            for key1,value1 in value.items():
                if key1 == "WRITE":
                    value[key1] = value[key1] + 5
        if key == "SSD3":
            value["TIMEOUT"] = 2

    temp = {}
    temp["READ"] = 100
    temp["WRITE"] = 200
    devices["SSD4"] = temp
    return devices

devices = {
    "SSD1": {"READ": 10, "WRITE": 20},
    "SSD2": {"READ": 30, "WRITE": 40},
    "SSD3": {"READ": 50, "WRITE": 60}
}
get_item = findout_elements(devices)
print(get_item)

