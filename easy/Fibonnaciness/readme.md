# A. Fibonacciness

**Platform:** Codeforces  
**Problem:** A. Fibonacciness  
**Language:** Python 3  
**Topics:** Mathematics, Brute Force, Implementation

## Problem Explanation

We are given five array elements:

`a1, a2, a3, a4, a5`

The values of `a1`, `a2`, `a4`, and `a5` are known. We can choose any integer value for `a3`.

The goal is to maximize the number of times the following Fibonacci conditions hold:

- `a3 = a1 + a2`
- `a4 = a2 + a3`
- `a5 = a3 + a4`

There are three conditions to check, so the maximum possible Fibonacciness is 3.

## Approach: Try All Possible Candidates

We can determine the values of `a3` that satisfy each individual condition:

1. From the first condition: `a3 = a1 + a2`
2. From the second condition: `a3 = a4 - a2`
3. From the third condition: `a3 = a5 - a4`

These are the only three candidate values we need to test.

For each candidate:
- Check all three Fibonacci conditions.
- Count how many conditions are satisfied.
- Update the maximum count.

Finally, print the maximum count.

## Python Solution

```python
t = int(input())

for _ in range(t):
    a1, a2, a4, a5 = map(int, input().split())

    candidates = [a1 + a2, a4 - a2, a5 - a4]

    ans = 0

    for a3 in candidates:
        count = 0

        if a3 == a1 + a2:
            count += 1

        if a4 == a2 + a3:
            count += 1

        if a5 == a3 + a4:
            count += 1

        ans = max(ans, count)

    print(ans)
```

## Example

**Input:**
```text
6
1 1 3 5
1 3 2 1
8 10 28 100
100 1 100 1
1 100 1 100
100 100 100 100
```

**Output:**
```text
3
2
2
1
1
2
```

## Complexity Analysis

- **Time Complexity:** O(1) per test case. Only three candidate values are checked.
- **Space Complexity:** O(1). A fixed-size list is used.

## Key Takeaways

- Convert mathematical conditions into equations.
- Identify possible values of the unknown variable.
- Try a small number of candidates instead of checking every integer.
- Use simple implementation and maximum-count tracking to solve the problem efficiently.

**Conclusion:** The problem can be solved in constant time per test case by checking the three possible values of the unknown middle element.