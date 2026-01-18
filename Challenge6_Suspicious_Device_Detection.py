def repeatedNTimes(nums):
    n = len(nums) // 2
    freq = {}

    for x in nums:
        freq[x] = freq.get(x, 0) + 1
        if freq[x] == n:
            return x
print(repeatedNTimes([2,1,2,5,3,2]))

