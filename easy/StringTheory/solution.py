
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input().strip()

    if k == 0:
        if s < s[::-1]:
            print("YES")
        else:
            print("NO")
    else:
        if len(set(s)) > 1:
            print("YES")
        else:
            print("NO")
