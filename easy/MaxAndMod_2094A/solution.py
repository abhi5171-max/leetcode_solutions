
t = int(input())

for _ in range(t):
    n = int(input())

    if n % 2 == 0:
        print(-1)
    else:
        print(n, *range(1, n))
