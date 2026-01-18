
import sys
input = sys.stdin.readline
N, K, Q = map(int, input().split())
temp = list(map(int, input().split()))
#next K-warmer
next_hot = [-1] * N
stack = []
for i in range(N):
    while stack and temp[i] >= temp[stack[-1]] + K:
        next_hot[stack.pop()] = i
    stack.append(i)
    print(stack)
# next K-colder
next_cold = [-1] * N
stack = []
for i in range(N):
    while stack and temp[i] <= temp[stack[-1]] - K:
        next_cold[stack.pop()] = i
    stack.append(i)
    print(stack)
# final alert day
alert = [0] * N
for i in range(N):
    h, c = next_hot[i], next_cold[i]
    if h == -1 and c == -1:
        alert[i] = 0
    elif h == -1:
        alert[i] = c
    elif c == -1:
        alert[i] = h
    else:
        alert[i] = min(h, c)
#prefix sum
pref = [0] * N
pref[0] = 1 if alert[0] != 0 else 0
for i in range(1, N):
    pref[i] = pref[i - 1] + (1 if alert[i] != 0 else 0)
# processing the  queries
for i in range(Q):
    query = input().split()
    if query[0] == "NEXT":
        x = int(query[1])
        if alert[x] == 0:
            print("No Alert")
        else:
            print(alert[x])
    else:  # COUNT
        L, R = int(query[1]), int(query[2])
        if L == 0:
            print(pref[R])
        else:
            print(pref[R] - pref[L - 1])


