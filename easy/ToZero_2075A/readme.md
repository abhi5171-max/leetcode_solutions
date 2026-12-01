# A. To Zero

## Problem
You are given two integers `n` and `k`, where `k` is odd and at least 3.

The goal is to reduce `n` to zero using the minimum number of operations.

In each operation:
- If the current `n` is odd, subtract an odd number between 1 and `k`.
- If the current `n` is even, subtract an even number between 1 and `k`.

## Approach: Greedy + Mathematics

Since `k` is odd:

- The largest valid odd number is `k`.
- The largest valid even number is `k - 1`.

We always subtract the largest valid number to minimize the number of operations.

### Case 1: n is even

We repeatedly subtract `k - 1`.

The minimum number of operations is:

\[
ans = \left\lceil \frac{n}{k-1} \right\rceil
\]

### Case 2: n is odd

First subtract `k`, making the remaining number even.

Then repeatedly subtract `k - 1`.

The answer is:

\[
ans = 1 + \left\lceil \frac{n-k}{k-1} \right\rceil
\]

For integer arithmetic, ceiling division can be calculated as:

\[
\left\lceil \frac{a}{b} \right\rceil =
\frac{a+b-1}{b}
\]

using integer division.

## Python Solution

```python
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    if n % 2 == 0:
        ans = (n + (k - 2)) // (k - 1)
    else:
        remaining = n - k
        ans = 1 + (remaining + (k - 2)) // (k - 1)

    print(ans)
```

## Example

**Input:**
```text
8
39 7
9 3
6 3
999967802 3
5 5
6 5
999999999 3
1000000000 3
```

**Output:**
```text
7
4
3
499983901
1
2
499999999
500000000
```

## Complexity Analysis

Let `t` be the number of test cases.

- **Time Complexity:** O(1) per test case because we use only arithmetic operations.
- **Space Complexity:** O(1) because we use a constant amount of extra space.

## Key Learnings

- Greedy strategy: choosing the largest valid subtraction minimizes operations.
- Parity checking using `% 2`.
- Ceiling division using integer arithmetic.
- Handling large integers efficiently without loops.

