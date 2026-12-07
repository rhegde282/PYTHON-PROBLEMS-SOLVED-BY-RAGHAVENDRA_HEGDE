def insert_logs_check(logs):
    error_check = {}
    for item in logs:
        if "ERROR" in item:
            words_split = item.split()
            drive = words_split[0]
            drive_error = words_split[2]
            if drive in error_check:
                error_check[drive].append(drive_error)
            else:
                error_check[drive] = []
                error_check[drive].append(drive_error)
    return error_check

def convert_into_dictionary(error_check):
    temp_dictionary = error_check
    result = {}
    for key,value in temp_dictionary.items():
        temp = {}
        for item in value:
            temp[item] = temp.get(item,0) + 1
        result[key] = temp
    return result

logs = [
    "SSD1 ERROR TIMEOUT",
    "SSD2 ERROR READ_FAILURE",
    "SSD1 ERROR TIMEOUT",
    "SSD3 INFO INITIALIZED",
    "SSD2 ERROR WRITE_FAILURE",
    "SSD1 ERROR READ_FAILURE",
    "SSD3 ERROR TIMEOUT",
    "SSD2 INFO RECOVERED",
    "SSD1 ERROR WRITE_FAILURE"
]

error_check = insert_logs_check(logs)
complete_result = convert_into_dictionary(error_check)
print(complete_result)









