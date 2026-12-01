
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    if n % 2 == 0:
        ans = (n + (k - 2)) // (k - 1)
    else:
        remaining = n - k
        ans = 1 + (remaining + (k - 2)) // (k - 1)

    print(ans)
