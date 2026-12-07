from pkg_resources import empty_provider

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7,8,9],
    [14,15,16]
   ]

my_transepose = []

for i in range(len(matrix[0])):
    my_temp = []
    for j in range(len(matrix)):
        my_temp.append(matrix[j][i])
    my_transepose.append(my_temp)
print(my_transepose)

