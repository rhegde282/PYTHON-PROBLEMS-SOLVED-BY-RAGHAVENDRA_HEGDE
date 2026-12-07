from collections import Counter

def find_anagrams(s, p):
    k = len(p)
    n = len(s)
    if k > n:
        return []

    need = Counter(p)           # frequency of chars in pattern
    win  = Counter(s[:k])       # frequency of first window
    result = []

    # check the first window
    if win == need:
        result.append(0)

    # slide the window
    for i in range(n - k):
        left = s[i]             # char going out
        right = s[i + k]        # char coming in

        # remove left char
        win[left] -= 1
        if win[left] == 0:
            del win[left]

        # add right char
        win[right] += 1

        # check match
        if win == need:
            result.append(i + 1)

    return result

# --- Example ---
s = "cbaebabacd"
p = "abc"
idxs = find_anagrams(s, p)
print("indices:", idxs)                       # [0, 6]
print("substrings:", [s[i:i+len(p)] for i in idxs])  # ['cba', 'bac']
