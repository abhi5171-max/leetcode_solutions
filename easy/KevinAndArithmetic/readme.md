# A. Kevin and Arithmetic

**Platform:** Codeforces  
**Problem:** A. Kevin and Arithmetic  
**Language:** Python 3  
**Topics:** Mathematics, Greedy, Parity

## Problem Explanation

We are given an array of `n` integers and an initially zero sum.

For every element, we add it to the current sum. If the resulting sum is even, Kevin earns one point, and the sum is repeatedly divided by 2 until it becomes odd.

Our task is to rearrange the array to maximize the total points.

## Approach: Greedy + Parity

The important observation is that after every operation, the sum becomes odd.

This means:

- Adding an odd number to an odd sum produces an even sum, earning one point.
- Adding an even number to an odd sum produces an odd sum, earning zero points.
- During the first operation, the sum is zero. Therefore, an even first element earns one point.

To maximize the points:

1. Count the number of odd elements.
2. Check whether at least one even element exists.
3. If an even element exists, place it first. The answer becomes `odd + 1`.
4. If all elements are odd, the first operation earns zero points, and every remaining operation earns one point. The answer becomes `n - 1`.

## Python Solution

```python
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    odd = sum(x % 2 == 1 for x in a)
    even = n - odd

    if even > 0:
        print(odd + 1)
    else:
        print(n - 1)
```

## Example

**Input:**
```text
5
1
1
2
1 2
3
2 4 6
4
1000000000 999999999 999999998 999999997
10
3 1 4 1 5 9 2 6 5 3
```

**Output:**
```text
0
2
1
3
8
```

## Complexity Analysis

- **Time Complexity:** O(n) per test case.
- **Space Complexity:** O(n) for storing the input array.

## Key Takeaways

- Understanding odd and even numbers can simplify arithmetic problems.
- Greedy rearrangement can maximize the number of points.
- Identifying useful mathematical observations helps avoid unnecessary simulation.

**Conclusion:** The problem can be solved efficiently in linear time by counting odd and even elements instead of simulating every possible arrangement.