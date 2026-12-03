
t = int(input())

for _ in range(t):
    n, m = map(int, input().split())

    matrix = [input().strip() for _ in range(n)]

    odd_rows = 0
    odd_cols = 0

    for i in range(n):
        if matrix[i].count('1') % 2 != 0:
            odd_rows += 1

    for j in range(m):
        count = 0
        for i in range(n):
            if matrix[i][j] == '1':
                count += 1

        if count % 2 != 0:
            odd_cols += 1

    print(max(odd_rows, odd_cols))
