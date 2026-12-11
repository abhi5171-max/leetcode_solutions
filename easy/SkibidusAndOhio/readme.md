# B. Skibidus and Ohio

**Platform:** Codeforces  
**Problem:** B. Skibidus and Ohio  
**Language:** Python 3  
**Topics:** Strings, Greedy, Implementation

## Problem Summary

Given a string containing lowercase English letters, we can perform an operation when two adjacent characters are equal.

In one operation:
1. Choose two adjacent equal characters.
2. Replace the first character with any lowercase letter.
3. Remove the second character.

The objective is to find the minimum possible length of the string after performing any number of operations.

## Approach

The key observation is that the answer depends on whether the string contains at least one pair of adjacent equal characters.

### Case 1: At least one adjacent pair exists

If two adjacent characters are equal, we can repeatedly perform operations and choose replacement characters that create another adjacent equal pair.

Eventually, the entire string can be reduced to a single character.

Answer:

`1`

### Case 2: No adjacent pair exists

If every pair of neighboring characters is different, no operation can be performed.

The string remains unchanged.

Answer:

`len(s)`

## Python Solution

```python
t = int(input())

for _ in range(t):
    s = input().strip()

    possible = False

    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            possible = True
            break

    if possible:
        print(1)
    else:
        print(len(s))
```

## Example

**Input:**
```text
4
baa
skibidus
cc
ohio
```

**Output:**
```text
1
8
1
4
```

## Complexity Analysis

- **Time Complexity:** O(n) per test case, where n is the length of the string.
- **Space Complexity:** O(1) auxiliary space.

## Key Learning

- Identify adjacent character patterns in strings.
- Use greedy observations to simplify operations.
- Recognize when one valid operation can lead to repeated reductions.
- Avoid unnecessary simulation when a direct observation is sufficient.

**Conclusion:** If the string contains at least one pair of equal adjacent characters, the minimum length is 1. Otherwise, the answer is the original string length.