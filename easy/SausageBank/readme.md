# Codeforces - A. SauSaGe Bank

## Problem

Hamed deposits 1 dollar into a bank.

Every day:
1. The bank doubles the current balance.
2. Hamed can withdraw all the money.
3. After withdrawing, the bank balance resets to 1 dollar.

The bank operates for exactly `n` days.

Hamed must withdraw money on exactly `k` different days. Find the maximum total amount he can withdraw.

## Approach: Greedy + Mathematical Observation

The bank doubles the balance every day.

If Hamed waits `d` days before withdrawing, the amount received is:

```text
2^d
```

To maximize the total money, we should make one withdrawal period as long as possible and keep all other withdrawal periods as short as possible.

Since there must be exactly `k` withdrawals:
- `k - 1` withdrawal periods will have one day each.
- The remaining period will have `n - k + 1` days.

Therefore:

```text
Maximum amount = 2^(n-k+1) + 2*(k-1)
```

## Python Solution

```python
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    ans = (2 ** (n - k + 1)) + 2 * (k - 1)

    print(ans)
```

## Complexity Analysis

- **Time Complexity:** `O(n-k+1)` in terms of big-integer arithmetic for calculating the power of 2.
- **Space Complexity:** Depends on the size of the resulting integer.

## Key Concepts

- Greedy Algorithm
- Mathematical Observation
- Exponentiation
- Optimization

## Key Takeaway

When maximizing a sum of exponential rewards with a fixed total number of days, concentrating as many days as possible into one withdrawal period produces the maximum result.

Python integers support arbitrarily large values, so the solution does not have fixed-width integer overflow.
