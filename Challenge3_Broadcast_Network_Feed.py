from collections import deque
import sys

def solve():
    input = sys.stdin.readline
    # Input
    N, Q, K = map(int, input().split())
    #  subs[u] = set of units u subscribes to
    subs = [set() for _ in range(N + 1)]
    # Messages per unit: messages[u] = deque of (time, id, isCritical)
    messages = [deque() for _ in range(N + 1)]
    current_time = 0
    next_msg_id = 1
    # Process operations
    for I in range(Q):
        parts = input().split()
        current_time += 1
        if parts[0] == 'B':
            u = int(parts[1])
            m = int(parts[2])
            is_critical = (m % 3 == 0)
            messages[u].append((current_time, next_msg_id, is_critical))
            next_msg_id += 1
            # Keep only last K messages
            if len(messages[u]) > K:
                messages[u].popleft()
        elif parts[0] == 'S':
            u = int(parts[1])
            v = int(parts[2])
            subs[u].add(v)
        elif parts[0] == 'U':
            u = int(parts[1])
            v = int(parts[2])
            subs[u].discard(v)
        else:  # F u
            u = int(parts[1])
            visible = []
            # Own messages
            visible.extend(messages[u])
            # Subscribed units' messages
            for v in subs[u]:
                visible.extend(messages[v])
            if not visible:
                print("EMPTY")
                continue
            # Sort by time DESC, critical DESC
            visible.sort(key=lambda x: (-x[0], -x[2]))
            # Output up to 10 message IDs
            result = [str(msg[1]) for msg in visible[:10]]
            print(" ".join(result))


if __name__ == "__main__":
    solve()

