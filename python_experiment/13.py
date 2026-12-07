str = "cbaebabacd"
pat = "abc"
ana_match = []
k = len(pat)
for i in range(len(str)-len(pat)):
    sub_str = str[i:i+k]
    if "".join(sorted(sub_str)) == pat:
        print(sub_str)
