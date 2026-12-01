# B. The Third Side

## Problem
You are given an array of `n` positive integers.

Repeatedly choose two distinct elements `a` and `b`, then replace them with a positive integer `x` such that `a`, `b`, and `x` form a non-degenerate triangle.

Continue until only one element remains.

Find the maximum possible value of that final element.

## Approach: Greedy + Mathematics

According to the triangle inequality:

\[
a+b>x
\]

Since `x` must be a positive integer, the maximum possible value is:

\[
x=a+b-1
\]

Therefore, in every operation, we should choose the largest possible value of `x`.

Each operation replaces `a` and `b` with `a+b-1`.

The total sum decreases by exactly 1 after each operation.

Initially, the sum is:

\[
S=\sum_{i=1}^{n}a_i
\]

To reduce `n` elements to one element, exactly `n-1` operations are required.

Therefore:

\[
\boxed{Answer=\sum a_i-(n-1)}
\]

## Python Solution

```python
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    ans = sum(a) - (n - 1)

    print(ans)
```

## Example

**Input:**
```text
4
1
10
3
998 244 353
5
1 2 3 4 5
9
9 9 8 2 4 4 3 5 3
```

**Output:**
```text
10
1593
11
39
```

## Complexity Analysis

- **Time Complexity:** O(n) per test case, because we calculate the sum of the array.
- **Space Complexity:** O(n) for storing the array.

## Key Learnings

- Triangle inequality.
- Greedy selection of the maximum valid value.
- Mathematical optimization.
- Recognizing that every operation decreases the total sum by exactly one.

**Important Formula:**

\[
\boxed{Answer=\text{Sum of array}-(n-1)}
\]
