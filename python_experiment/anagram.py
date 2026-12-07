s = "  Good   Morning hello world  "
flag = 0
count = 0

for ch in s:
    if ch == " ":
        flag = 0   # reset when space found
    else:
        if flag == 0:   # new word starts
            count = count + 1
            flag = 1

print(count)
