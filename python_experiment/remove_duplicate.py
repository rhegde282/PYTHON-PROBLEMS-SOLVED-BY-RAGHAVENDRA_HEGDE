#!/usr/bin/python
my_list = [4, 5, 4, 2, 2, 3]
my_new_list = []
for num in my_list:
    if num not in my_new_list:
        my_new_list.append(num)
    else:
        pass

print(my_new_list)