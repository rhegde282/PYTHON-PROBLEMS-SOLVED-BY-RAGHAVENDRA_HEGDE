s1 = "trg"
s2 = "rte"
seen = set(s1)
flag = 0
if len(s1) != len(s2):
    print("strings are not anagram")
    exit()
else:
    for ch in seen:
        count1 = s1.count(ch)
        count2 = s2.count(ch)
        if count1 != count2:
            print("not anagagram string")
            flag = 1
            exit()

if flag == 0:
      print("anagram")