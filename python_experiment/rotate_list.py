#!/usr/bin/python
nums = [1,2,3,4,5]
k = 2
rotate_list = nums[-2:] + nums[:-2]
print(rotate_list)