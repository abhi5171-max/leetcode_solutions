# A. Skibidus and Amog'u

**Platform:** Codeforces  
**Problem:** A. Skibidus and Amog'u  
**Language:** Python 3  
**Topics:** Strings, String Manipulation, Implementation

## Problem Summary

We are given a noun in its singular form. Every singular noun ends with `"us"`.

To convert it into its plural form:
- Remove the suffix `"us"`.
- Append `"i"` to the remaining root.

For example:

`amogus` → `amogi`

The root can also be empty, so:

`us` → `i`

## Approach

Python string slicing makes this problem simple.

The expression:

```python
s[:-2]
```

removes the last two characters of the string.

Then we append `"i"`:

```python
s[:-2] + "i"
```

This directly produces the required plural form.

## Python Solution

```python
t = int(input())

for _ in range(t):
    s = input().strip()
    print(s[:-2] + "i")
```

## Example

**Input:**

```text
9
us
sus
fungus
cactus
sussus
amogus
chungus
ntarsus
skibidus
```

**Output:**

```text
i
si
fungi
cacti
sussi
amogi
chungi
ntarsi
skibidi
```

## Complexity Analysis

- **Time Complexity:** O(n) per test case, where n is the length of the string.
- **Space Complexity:** O(n) for the resulting string.

## Key Learning

- Understand Python string slicing.
- Remove suffixes using negative indexing.
- Perform simple string transformations efficiently.
- Handle edge cases such as an empty root.

**Conclusion:** The problem is solved using a simple string slicing operation: `s[:-2] + "i"`.