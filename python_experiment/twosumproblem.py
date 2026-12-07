#!/usr/bin/python
nums = [2,7,11,15,3,6,5,4,7,2]
target = 9
my_list = []
for i,num in enumerate(nums):
    complement = target - num
    for j in range(i+1,len(nums)):
        if nums[j] == complement:
            pair = (i,j)
            my_list.append(pair)
        else:
            pass
print(my_list)



