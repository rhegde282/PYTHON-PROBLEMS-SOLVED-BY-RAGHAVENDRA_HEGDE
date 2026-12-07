s = [1,2,3,4]
my_list = []
num = 1
for i in range(len(s)):
    num = 1
    for j in range(i+1,len(s)):
        num = num * s[j]
    for j in range(0,i):
        num = num * s[j]
    my_list.append(num)

print(my_list)
