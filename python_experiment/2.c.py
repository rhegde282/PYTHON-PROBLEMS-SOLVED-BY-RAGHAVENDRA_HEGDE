s = "hello world good morning"
cap = s.split()
capital = []
print(s)
for word in cap:
    word = word[0].upper() + word[1:]
    capital.append(word)
sent = " ".join(capital)
print(sent)
