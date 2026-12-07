array = [3,3,4,2,3,3,5,3,2,2,2,2,2,2,2,2,2,2,2,2,2]
uniq = set(array)
dict_freq = {}
item_more = []
for num in array:
    if num in dict_freq:
        dict_freq[num] = dict_freq[num] + 1
    else:
        dict_freq[num] = 1
for key,item in dict_freq.items():
    if item > len(array) // 2:
        item_more.append(key)
print(item_more)
