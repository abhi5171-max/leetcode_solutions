
def solve():
    t = int(input())

    for _ in range(t):
        a, b, x = map(int, input().split())

        if x % (a + b) >= a:
            print("YES")
        else:
            print("NO")


if __name__ == "__main__":
    solve()
