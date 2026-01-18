def findAnagrams(s: str, p: str):
    n, m = len(s), len(p)
    if m > n:
        return []
    result = []
    # Frequency arrays for p and sliding window
    freq_p = [0] * 26
    freq_w = [0] * 26
    # Build frequency of p
    for ch in p:
        freq_p[ord(ch) - ord('a')] += 1
    # First window
    for i in range(m):
        freq_w[ord(s[i]) - ord('a')] += 1
    if freq_w == freq_p:
        result.append(0)
    # Slide the window
    for i in range(m, n):
        # add new character
        freq_w[ord(s[i]) - ord('a')] += 1
        # remove old character
        freq_w[ord(s[i - m]) - ord('a')] -= 1
        if freq_w == freq_p:
            result.append(i - m + 1)
    return result
print(findAnagrams("cbaebabacd","abc"))