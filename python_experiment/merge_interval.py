matrix = [[1,2,3],[4,5,6],[7,8,9],[10,12,13]]
transpose = []
for i in range(len(matrix[0])):
    temp = []
    for j in range(len(matrix)):
      temp.append(matrix[j][i])
    transpose.append(temp)
print(transpose)
