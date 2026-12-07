s = "hello good morning"
flag = 0
split_list = []
word = ""
for ch in s:
       if flag == 0:
          if ch != " ":
             word = word + ch
          else:
             split_list.append(word)
             flag = 1
       else:
             if ch == " ":
                pass
             else:
                flag = 0

 print(split_list)