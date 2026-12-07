a = [1, 4, 2, 10, 23, 3, 1, 0, 20]
sum = 0
heighest_num = []
for i in range(len(a)-1):
    sum = a[i] + a[i+1]
    heighest_num.append(sum)
print(heighest_num)
print(max(heighest_num))


