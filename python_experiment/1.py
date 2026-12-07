#!/usr/bin/python
s = "hello"
rev = ""
for ch in s:
    rev = ch + rev
print(rev)
print(s[::-1])

s = "education"
count = 0
for ch in s:
    if ch in "aeiou":
        count = count + 1
print(count)








