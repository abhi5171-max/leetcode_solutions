# A. Serval and String Theory

## Problem
You are given a string `s` and an integer `k`.

A string is called universal if it is lexicographically smaller than its reverse.

You can perform at most `k` swaps of any two characters. Determine whether it is possible to make the string universal.

## Approach

We divide the problem into two cases.

### Case 1: k = 0

No swaps are allowed. We directly compare the original string with its reverse.

```python
s < s[::-1]
```

If the condition is true, print `YES`; otherwise, print `NO`.

### Case 2: k > 0

At least one swap is allowed.

- If all characters are identical, swapping cannot change the string. Therefore, the answer is `NO`.
- If at least two distinct characters exist, one swap is sufficient to make the string universal. Therefore, the answer is `YES`.

We use `set(s)` to count the distinct characters.

## Python Solution

```python
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input().strip()

    if k == 0:
        if s < s[::-1]:
            print("YES")
        else:
            print("NO")
    else:
        if len(set(s)) > 1:
            print("YES")
        else:
            print("NO")
```

## Example

**Input:**
```text
8
1 10000
a
3 3
rev
6 0
string
6 0
theory
9 2
universal
19 0
codeforcesecrofedoc
19 1
codeforcesecrofedoc
3 1
zzz
```

**Output:**
```text
NO
YES
NO
YES
YES
NO
YES
NO
```

## Complexity Analysis

Let `n` be the length of the string.

- **Time Complexity:** O(n) per test case.
  - Reversing and comparing the string takes O(n).
  - Creating a set of characters takes O(n).
- **Space Complexity:** O(n) for the reversed string or set.

## Key Learning

- Lexicographical string comparison.
- String reversal using slicing (`s[::-1]`).
- Using sets to find distinct characters.
- Greedy observation: when at least one swap is allowed, two distinct characters are sufficient to make the string universal.
