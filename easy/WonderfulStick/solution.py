
t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    small = s.count('<')

    ans = [small + 1]

    low = small
    high = small + 2

    for ch in s:
        if ch == '<':
            ans.append(low)
            low -= 1
        else:
            ans.append(high)
            high += 1

    print(*ans)
