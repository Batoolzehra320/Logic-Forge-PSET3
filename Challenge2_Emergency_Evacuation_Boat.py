def solve():
    import sys
    input = sys.stdin.readline

    N, Q, limit = map(int, input().split())
    weights = list(map(int, input().split()))
    priority = list(map(int, input().split()))

    people = [(weights[i], priority[i]) for i in range(N)]

    def can_pair(p1, p2):
        return (
            p1[0] + p2[0] <= limit and
            not (p1[1] == 1 and p2[1] == 1)
        )

    people_sorted = sorted(people)
    l, r = 0, N - 1
    boats = 0

    while l <= r:
        if l < r and can_pair(people_sorted[l], people_sorted[r]):
            l += 1
            r -= 1
        else:
            r -= 1
        boats += 1

    print(f"Minimum boats = {boats}")

    for _ in range(Q):
        query = input().split()

        if query[0] == "CANPAIR":
            x, y = int(query[1]), int(query[2])
            if can_pair((weights[x], priority[x]),
                        (weights[y], priority[y])):
                print("Yes")
            else:
                print("No")
        else:
            B = int(query[1])
            l, r = 0, N - 1
            boats_used = 0
            evacuated = 0

            while l <= r and boats_used < B:
                if l < r and can_pair(people_sorted[l], people_sorted[r]):
                    evacuated += 2
                    l += 1
                    r -= 1
                else:
                    evacuated += 1
                    r -= 1
                boats_used += 1

            print(N - evacuated)


if __name__ == "__main__":
    solve()

