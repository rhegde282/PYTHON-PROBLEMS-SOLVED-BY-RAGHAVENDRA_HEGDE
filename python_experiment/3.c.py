s = "computer"
modify = []
for ch in s:
    modify.append(ch)

for i in range(len(modify)):
    if modify[i] in "aeiou":
        modify[i] = "*"
modify = "".join(modify)
print(modify)

