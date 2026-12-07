a = [1, 4, 2, 10, 23, 3, 1, 0, 20]
k = 3
max_window_sum = []
window_sum = sum(a[:k])
max_sum = window_sum
max_window_sum.append(window_sum)
for i in range(k,len(a)):
    window_sum += a[i] - a[i-k]
    max_window_sum.append(window_sum)
print(max_window_sum)
