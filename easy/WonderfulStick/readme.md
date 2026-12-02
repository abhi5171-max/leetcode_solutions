# A. Wonderful Sticks

## Problem
You are given `n` distinct sticks with lengths from `1` to `n` and a string `s` of length `n-1`.

The string describes how each next element must compare with all previous elements:

- `<` means the next element must be smaller than every previous element.
- `>` means the next element must be larger than every previous element.

Construct any valid arrangement of the sticks.

## Approach: Greedy Construction

First, count the number of `<` characters in the string.

Let:

```python
small = s.count('<')
```

We start the answer with:

\[
small+1
\]

Maintain two pointers:

- `low = small`: the next smallest unused number.
- `high = small + 2`: the next largest unused number.

Traverse the string:

- If the current character is `<`, append `low` and decrease `low` by one.
- If the current character is `>`, append `high` and increase `high` by one.

This ensures that every new element is either smaller or larger than all previously selected elements, according to the given requirement.

## Python Solution

```python
t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    small = s.count('<')

    ans = [small + 1]

    low = small
    high = small + 2

    for ch in s:
        if ch == '<':
            ans.append(low)
            low -= 1
        else:
            ans.append(high)
            high += 1

    print(*ans)
```

## Example

**Input:**
```text
5
2
<
5
<<><
2
>
3
<>
7
><>>><
```

**Output:**
```text
2 1
4 3 2 5 1
1 2
2 1 3
3 4 2 5 6 7 1
```

## Complexity Analysis

Let `n` be the number of sticks.

- **Time Complexity:** O(n) per test case. Counting `<` and constructing the answer both take linear time.
- **Space Complexity:** O(n) for storing the resulting arrangement.

## Key Learnings

- Greedy construction.
- Counting characters in strings.
- Using two pointers to assign the smallest and largest unused values.
- Constructing permutations while satisfying prefix minimum and maximum conditions.
