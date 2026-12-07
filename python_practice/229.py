def func_find_regression(previous_build_parm,current_build_param):
    regression_find_dict = {}
    for key,value in previous_build_parm.items():
        if previous_build_parm[key] == "PASS" and current_build_param[key] == "PASS":
            if "no-change" in regression_find_dict:
                regression_find_dict["no-change"].append(key)
            else:
                regression_find_dict["no-change"] = [key]
        if  previous_build_parm[key] == "PASS" and current_build_param[key] == "FAIL":
            if "regression" in regression_find_dict:
                regression_find_dict["regression"].append(key)
            else:
                regression_find_dict["regression"] = [key]
        if  previous_build_parm[key] == "FAIL" and current_build_param[key] == "PASS":
            if "recovered" in regression_find_dict:
                regression_find_dict["recovered"].append(key)
            else:
                regression_find_dict["recovered"] = [key]

    return regression_find_dict


previous_build = {
    "test_boot": "PASS",
    "test_usb": "PASS",
    "test_nvme": "PASS",
    "test_wifi": "FAIL",
    "test_audio": "PASS"
}
current_build = {
    "test_boot": "PASS",
    "test_usb": "FAIL",
    "test_nvme": "FAIL",
    "test_wifi": "PASS",
    "test_audio": "PASS"
}

find_regression_build = func_find_regression(previous_build,current_build)
print(find_regression_build)
