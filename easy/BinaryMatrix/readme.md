# A. Binary Matrix

**Platform:** Codeforces  
**Problem:** A. Binary Matrix  
**Language:** Python 3

## Problem Description

Given a binary matrix of size n × m, find the minimum number of elements that must be changed so that:

1. XOR of all elements in every row equals 0.
2. XOR of all elements in every column equals 0.

## Approach

Since XOR of binary values is 0 when the number of ones is even, every row and column must contain an even number of ones.

1. Count rows having an odd number of ones.
2. Count columns having an odd number of ones.
3. Calculate the maximum of these two counts.

**Formula:**

`answer = max(odd_rows, odd_cols)`

## Python Solution

```python
t = int(input())

for _ in range(t):
    n, m = map(int, input().split())
    matrix = [input().strip() for _ in range(n)]

    odd_rows = 0
    odd_cols = 0

    for i in range(n):
        if matrix[i].count('1') % 2:
            odd_rows += 1

    for j in range(m):
        count = 0
        for i in range(n):
            if matrix[i][j] == '1':
                count += 1

        if count % 2:
            odd_cols += 1

    print(max(odd_rows, odd_cols))
```

## Complexity Analysis

- **Time Complexity:** O(n × m)
- **Space Complexity:** O(n × m)

## Key Learning

- Binary matrices
- Bitwise XOR
- Parity checking
- Matrix traversal
- Greedy mathematical observation
