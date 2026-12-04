# A. In Search of Convenience

**Platform:** Codeforces  
**Contest:** Teza Round 1 (Codeforces Round 1015, Div. 1 + Div. 2)  
**Problem:** A. In Search of Convenience  
**Language:** Python 3

## Problem Description

Given the router coordinates `(x0, y0)` and coverage radius `R`, find any integer-coordinate point `(x, y)` whose distance from the router is exactly `R`.

The required condition is:

\[
(x-x_0)^2+(y-y_0)^2=R^2
\]

## Approach

Use the Pythagorean theorem.

We can always select a point exactly R units to the right of the router.

Choose:

- `x = x0 + R`
- `y = y0`

Verification:

\[
(x_0+R-x_0)^2+(y_0-y_0)^2=R^2
\]

Thus, the condition is always satisfied.

## Python Solution

```python
t = int(input())

for _ in range(t):
    x0, y0, r = map(int, input().split())

    x = x0 + r
    y = y0

    print(x, y)
```

## Complexity Analysis

- **Time Complexity:** O(1) per test case.
- **Auxiliary Space Complexity:** O(1).

## Key Learning

- Coordinate geometry
- Pythagorean theorem
- Mathematical observations
- Constructive algorithms

## Conclusion

Instead of searching for possible coordinates, a simple mathematical observation gives us a valid answer directly. Moving R units horizontally always produces a point on the circle boundary.