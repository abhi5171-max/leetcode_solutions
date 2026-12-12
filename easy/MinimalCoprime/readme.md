# A. Minimal Coprime

**Platform:** Codeforces  
**Problem:** A. Minimal Coprime  
**Language:** Python 3  
**Topics:** Mathematics, Number Theory, GCD, Observation

## Problem Summary

Given a segment of positive integers `[l, r]`, we need to count how many minimal coprime segments it contains.

A segment `[a, b]` is coprime if:

\[
\gcd(a,b)=1
\]

A coprime segment is minimal if it does not contain any smaller coprime segment.

## Approach

The important observation is that only two types of segments can be minimal coprime:

### 1. Single-element segment `[1, 1]`

Since:

\[
\gcd(1,1)=1
\]

`[1,1]` is a minimal coprime segment.

### 2. Adjacent-element segments `[x, x+1]`, where x >= 2

Consecutive integers are always coprime:

\[
\gcd(x,x+1)=1
\]

There is no smaller coprime segment inside such a pair.

Any segment containing more than two elements cannot be minimal because it contains a smaller adjacent coprime segment.

## Mathematical Formula

The answer consists of:

- One additional segment if `l == 1`.
- The number of adjacent pairs `[x, x+1]` contained in `[l, r]`, where `x >= 2`.

Therefore:

\[
\text{Answer}=[l=1]+\max(0,r-\max(l,2))
\]

## Python Solution

```python
t = int(input())

for _ in range(t):
    l, r = map(int, input().split())

    ans = 0

    if l == 1:
        ans += 1

    ans += max(0, r - max(l, 2))

    print(ans)
```

## Example

**Input:**

```text
6
1 2
1 10
49 49
69 420
1 1
9982 44353
```

**Output:**

```text
1
9
0
351
1
34371
```

## Complexity Analysis

- **Time Complexity:** O(1) per test case.
- **Space Complexity:** O(1).

## Key Learning

- Understand the properties of consecutive integers.
- Use GCD properties to identify coprime segments.
- Recognize minimal structures instead of checking every possible subsegment.
- Convert a potentially expensive counting problem into a constant-time mathematical formula.

**Conclusion:** Only `[1,1]` and adjacent pairs `[x,x+1]` for x >= 2 are minimal coprime segments. We can count them directly using a simple formula.