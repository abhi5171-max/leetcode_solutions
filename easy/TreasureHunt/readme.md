# A. Treasure Hunt

**Platform:** Codeforces  
**Contest:** Codeforces Round 1012 (Div. 2)  
**Problem:** A. Treasure Hunt  
**Language:** Python 3  
**Topics:** Mathematics, Implementation

## Problem Description

Little B and Little K take turns digging for treasure buried at depth `x`.

- Little B digs `a` meters per day.
- Little K digs `b` meters per day.
- Little B starts first.

Determine whether Little K digs up the treasure first.

Print `YES` if Little K wins; otherwise, print `NO`.

## Approach

The key observation is that both players dig alternately, with Little B starting first.

The winner can be determined by comparing their daily digging amounts:

- If `a < b`, Little K wins.
- Otherwise, Little B wins.

## Python Solution

```python
def solve():
    t = int(input())

    for _ in range(t):
        a, b, x = map(int, input().split())

        if a < b:
            print("YES")
        else:
            print("NO")


if __name__ == "__main__":
    solve()
```

## Complexity Analysis

- **Time Complexity:** `O(1)` per test case.
- **Auxiliary Space Complexity:** `O(1)`.

## Key Learnings

- Comparing values to determine a winner.
- Understanding alternating turns.
- Identifying mathematical observations instead of unnecessary simulation.

## Conclusion

The problem can be solved using a simple comparison between `a` and `b`, giving constant-time complexity per test case.

**Tags:** `Codeforces` `Python` `Math` `Implementation`