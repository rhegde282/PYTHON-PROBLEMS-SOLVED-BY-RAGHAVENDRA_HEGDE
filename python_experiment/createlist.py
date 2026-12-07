my_list = [12,15,10,13,14,15,12,8,7,10,12,14,13]
my_dict = {}
for item in my_list:
    if item not in my_dict:
        my_dict[item] = 1
    else:
        my_dict[item] = my_dict[item] + 1
print(my_dict)




