def func_find_uniq_word(dict1, dict2):
    uniq_key_list = []
    for key in dict1.keys():
        if key not in dict2:
            uniq_key_list.append(key)
    for key in dict2.keys():
        if key not in dict1:
            uniq_key_list.append(key)
    return uniq_key_list
dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"b": 40, "c": 50, "d": 60}
uniq_key = func_find_uniq_word(dict1,dict2)
print(uniq_key)
