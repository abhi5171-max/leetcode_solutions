
def solve():
    t = int(input())

    for _ in range(t):
        n, m = map(int, input().split())
        grid = [input().strip() for _ in range(n)]

        possible = True

        for i in range(1, n):
            for j in range(1, m):

                if grid[i][j] == '1':
                    row_full = all(grid[i][k] == '1' for k in range(j))
                    col_full = all(grid[k][j] == '1' for k in range(i))

                    if not row_full and not col_full:
                        possible = False
                        break

            if not possible:
                break

        print("YES" if possible else "NO")


if __name__ == "__main__":
    solve()
