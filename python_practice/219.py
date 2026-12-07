
def func_count_duplicate(data_param):
    dup_count = {}
    for key,value in data_param.items():
        dup_count[value] = dup_count.get(value,0) + 1
    return dup_count
data = {
    "a": 10,
    "b": 20,
    "c": 10,
    "d": 30,
    "e": 20,
    "f": 40
}
duplicate_count = func_count_duplicate(data)
print(duplicate_count)