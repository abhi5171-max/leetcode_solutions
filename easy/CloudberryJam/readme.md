# A. Cloudberry Jam

## Problem
Given the number of jars of jam to prepare, calculate the amount of cloudberries required.

Equal amounts of cloudberries and sugar are used. During cooking, one quarter of the mixture evaporates.

## Approach
Let the amount of cloudberries be `x` kg.

- Sugar required = `x` kg.
- Total mixture = `2x` kg.
- After evaporation, the remaining jam is:

\[
2x \times \frac{3}{4} = \frac{3x}{2}
\]

Each jar requires 3 kg of jam. Therefore:

\[
\frac{3x}{2}=3n
\]

Simplifying:

\[
x=2n
\]

Thus, multiply the number of jars by 2.

## Python Solution

```python
t = int(input())

for _ in range(t):
    n = int(input())
    print(2 * n)
```

## Example

**Input:**
```text
2
1
3
```

**Output:**
```text
2
6
```

## Complexity Analysis

- **Time Complexity:** \(O(1)\) per test case.
- **Space Complexity:** \(O(1)\).

## Key Learning
Use mathematical observation to convert a cooking or mixture problem into a simple formula.
