matrix = [
    [12,45,78],
    [34,56,90],
    [23,67,11],
    [69,33,22]
]
transpose = []
for i in range(len(matrix[0])):
    temp = []
    for j in range(len(matrix)):
        temp.append(matrix[j][i])
    transpose.append(temp)
print(transpose)


