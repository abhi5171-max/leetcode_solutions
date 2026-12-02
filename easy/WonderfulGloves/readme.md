# B. Wonderful Gloves

## Problem
You are given `n` colors of gloves.

For each color:
- `l[i]` represents the number of left gloves.
- `r[i]` represents the number of right gloves.

A matching pair consists of one left glove and one right glove of the same color.

Find the minimum number of gloves that must be picked to guarantee at least `k` matching pairs of different colors.

## Approach: Greedy + Sorting

We calculate the maximum number of gloves that can be picked while having matching pairs in at most `k-1` colors.

### Step 1: Calculate the base

For every color, choose all gloves from the side that has more gloves.

\[
base=\sum_{i=1}^{n}\max(l_i,r_i)
\]

### Step 2: Calculate additional gloves

To create a matching pair for a particular color, we can additionally take all gloves from its smaller side.

\[
extra_i=\min(l_i,r_i)
\]

Since we can have matching pairs in at most `k-1` colors without violating the condition, select the largest `k-1` values.

Sort the extra values in descending order.

### Step 3: Calculate the final answer

\[
\boxed{Answer=base+\sum extra[0:k-1]+1}
\]

The additional `1` ensures that at least `k` different colors have matching pairs.

## Python Solution

```python
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    l = list(map(int, input().split()))
    r = list(map(int, input().split()))

    base = 0
    extra = []

    for i in range(n):
        base += max(l[i], r[i])
        extra.append(min(l[i], r[i]))

    extra.sort(reverse=True)

    ans = base + sum(extra[:k - 1]) + 1

    print(ans)
```

## Example

**Input:**
```text
5
3 3
1 1 1
1 1 1
1 1
100
1
3 2
100 1 1
200 1 1
5 2
97 59 50 87 36
95 77 33 13 74
10 6
97 59 50 87 36 95 77 33 13 74
91 14 84 33 54 89 68 34 14 15
```

**Output:**
```text
6
101
303
481
1010
```

## Complexity Analysis

Let `n` be the number of colors.

- **Time Complexity:** O(n log n) per test case because we sort the additional glove counts.
- **Space Complexity:** O(n) for storing the arrays and extra values.

## Key Learnings

- Greedy strategy.
- Sorting in descending order.
- Understanding worst-case scenarios.
- Using maximum and minimum values to optimize selections.
- Applying the concept of maximum safe selections plus one.

**Important Formula:**

\[
\boxed{
Answer=
\sum\max(l_i,r_i)
+
\sum\text{largest }(k-1)\text{ values of }\min(l_i,r_i)
+1
}
\]
