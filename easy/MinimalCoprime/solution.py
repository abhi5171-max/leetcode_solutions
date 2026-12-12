
t = int(input())

for _ in range(t):
    l, r = map(int, input().split())

    ans = 0

    if l == 1:
        ans += 1

    ans += max(0, r - max(l, 2))

    print(ans)
