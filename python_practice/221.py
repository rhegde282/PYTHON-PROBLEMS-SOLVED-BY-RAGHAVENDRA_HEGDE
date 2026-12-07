dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"a": 10, "b": 25, "c": 35}
diff_list = []
for key,value in dict1.items():
    if dict1[key] == dict2[key]:
        pass
    else:
        if dict1[key] > dict2[key]:
            difference = dict1[key] - dict2[key]
        else:
            difference = dict2[key] - dict1[key]
        diff_list.append(difference)
print(diff_list)