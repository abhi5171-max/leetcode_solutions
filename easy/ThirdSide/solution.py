
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    ans = sum(a) - (n - 1)

    print(ans)
