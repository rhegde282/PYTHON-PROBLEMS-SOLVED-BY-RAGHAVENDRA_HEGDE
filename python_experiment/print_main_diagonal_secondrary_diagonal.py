s = [12,145,8,9,10,15,8,9,100,125,35,69]
even_count = 0
odd_count = 0
for elem in s:
    if elem % 2 == 0:
        even_count = even_count + 1
    else:
         odd_count = odd_count + 1
print(even_count,odd_count)


