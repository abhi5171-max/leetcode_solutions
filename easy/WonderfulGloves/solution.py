
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    l = list(map(int, input().split()))
    r = list(map(int, input().split()))

    base = 0
    extra = []

    for i in range(n):
        base += max(l[i], r[i])
        extra.append(min(l[i], r[i]))

    extra.sort(reverse=True)

    ans = base + sum(extra[:k - 1]) + 1

    print(ans)
