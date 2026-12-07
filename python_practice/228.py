def func_extract_error(logs_param):
    extracted_err = {}
    for item in logs_param:
        if "FAIL" in item:
            ssd,err_type,err = item.split()
            if ssd in extracted_err:
                extracted_err[ssd].append(err_type)
            else:
                extracted_err[ssd] = [err_type]
    return extracted_err
logs = [
    "SSD1 READ PASS",
    "SSD2 WRITE FAIL",
    "SSD1 WRITE FAIL",
    "SSD3 READ PASS",
    "SSD2 READ FAIL",
    "SSD1 TIMEOUT FAIL"
]
extracted_error_dict = func_extract_error(logs)
print(extracted_error_dict)
