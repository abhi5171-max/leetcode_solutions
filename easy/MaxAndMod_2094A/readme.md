# A. Max and Mod

**Platform:** Codeforces  
**Problem:** A. Max and Mod  
**Language:** Python 3  
**Difficulty:** Beginner

## Problem Description

Given an integer `n`, construct a permutation of length `n` such that for every index `i` (2 ≤ i ≤ n):

\[
\max(p_{i-1},p_i)\bmod i=i-1
\]

If no valid permutation exists, print `-1`.

## Approach

1. If `n` is even, print `-1`.
2. If `n` is odd, construct the permutation:

   `1, n, 2, 3, ..., n-1`

3. Print the resulting permutation.

## Python Solution

```python
t = int(input())

for _ in range(t):
    n = int(input())

    if n % 2 == 0:
        print(-1)
    else:
        print(1, n, *range(2, n))
```

## Complexity Analysis

- **Time Complexity:** O(n) per test case.
- **Space Complexity:** O(n) for storing the generated output.

## Key Learning

- Permutation construction
- Modular arithmetic
- Mathematical observations
- Handling multiple test cases

