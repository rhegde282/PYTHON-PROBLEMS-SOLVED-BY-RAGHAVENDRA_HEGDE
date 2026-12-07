matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for i in range(len(matrix)):
    row = 0
    for elem in matrix[i]:
        row = row + elem
    print(f"total for row{i} is {row}")




