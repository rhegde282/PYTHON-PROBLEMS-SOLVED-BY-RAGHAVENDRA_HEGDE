a = [[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
new_matrix_row = []
new_matrix_col = []
for i in range(len(a)):
    sum = 0
    for j in range(len(a[0])):
        sum = sum + a[i][j]
    new_matrix_row.append(sum)
print(new_matrix_row)