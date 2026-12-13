# Equilibrium Point

**Difficulty:** Easy

Given an integer array `arr`, find the first equilibrium point.

An equilibrium point is an index (0-based) where the sum of all elements before
it equals the sum of all elements after it. Return `-1` if no such index exists.

## Example 1

**Input:** `arr = [1, 2, 0, 3]`

**Output:** `2`

**Explanation:** The sum to the left of index `2` is `1 + 2 = 3`, and the sum to
the right is `3`.

## Example 2

**Input:** `arr = [1, 1, 1, 1]`

**Output:** `-1`

**Explanation:** There is no equilibrium index in the array.

## Example 3

**Input:** `arr = [-7, 1, 5, 2, -4, 3, 0]`

**Output:** `3`

**Explanation:** The sum to the left of index `3` is `-7 + 1 + 5 = -1`, and the
sum to the right is `-4 + 3 + 0 = -1`.

## Constraints

- `3 <= arr.size() <= 10^5`
- `-10^4 <= arr[i] <= 10^4`

**Problem link:** [Equilibrium Point](https://www.geeksforgeeks.org/problems/equilibrium-point-1587115620/1)
