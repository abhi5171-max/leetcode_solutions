# B. Pushing Balls

**Platform:** Codeforces  
**Problem:** B. Pushing Balls  
**Language:** Python 3  
**Topic:** Greedy, Matrix Traversal, Implementation

## Problem Description

Ecrade has an initially empty `n × m` grid. He can push balls into the grid from:

- The leftmost edge of any row.
- The topmost edge of any column.

When a ball encounters an occupied cell, the incoming ball occupies that cell and pushes the existing ball forward.

Given the final binary grid, determine whether it is possible to obtain that configuration using these operations.

## Approach

The solution uses a greedy matrix traversal.

A cell containing `1` can be occupied if:

1. It belongs to the first row, or
2. It belongs to the first column, or
3. The cell immediately above it contains `1`, or
4. The cell immediately to its left contains `1`.

Therefore, we only need to examine cells that are not in the first row or first column.

If a cell contains `1` and both its upper and left neighbors contain `0`, the configuration is impossible.

Otherwise, the configuration is valid.

## Python Solution

```python
def solve():
    t = int(input())

    for _ in range(t):
        n, m = map(int, input().split())
        grid = [input().strip() for _ in range(n)]

        possible = True

        for i in range(1, n):
            for j in range(1, m):
                if grid[i][j] == '1':
                    if grid[i - 1][j] == '0' and grid[i][j - 1] == '0':
                        possible = False
                        break

            if not possible:
                break

        print("YES" if possible else "NO")


if __name__ == "__main__":
    solve()
```

## Complexity Analysis

- **Time Complexity:** `O(n × m)` — Every relevant cell is visited at most once.
- **Space Complexity:** `O(n × m)` — The grid is stored in memory.

## Key Learnings

- Understanding how row-wise and column-wise operations affect a matrix.
- Identifying valid configurations using neighboring cells.
- Applying greedy observations to simplify a problem.
- Optimizing matrix traversal by checking only relevant positions.

## Conclusion

The problem can be solved efficiently using a simple greedy condition. By checking whether every occupied inner cell has an occupied neighbor above or to its left, we can determine whether the final configuration is achievable.

**Tags:** `Codeforces` `Python` `Greedy` `Matrix` `Implementation`