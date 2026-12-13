# 724. Find Pivot Index

**Difficulty:** Easy

Given an integer array `nums`, find its pivot index.

The pivot index is the index where the sum of all numbers strictly to its left
equals the sum of all numbers strictly to its right.

If the index is at the left edge of the array, the left sum is `0`. Likewise, if
the index is at the right edge, the right sum is `0`.

Return the leftmost pivot index. If no such index exists, return `-1`.

## Example 1

**Input:** `nums = [1,7,3,6,5,6]`

**Output:** `3`

**Explanation:**

- Left sum: `nums[0] + nums[1] + nums[2] = 1 + 7 + 3 = 11`
- Right sum: `nums[4] + nums[5] = 5 + 6 = 11`

## Example 2

**Input:** `nums = [1,2,3]`

**Output:** `-1`

**Explanation:** No index satisfies the pivot condition.

## Example 3

**Input:** `nums = [2,1,-1]`

**Output:** `0`

**Explanation:**

- Left sum: `0` (there are no elements to the left of index `0`)
- Right sum: `nums[1] + nums[2] = 1 + (-1) = 0`

## Constraints

- `1 <= nums.length <= 10^4`
- `-1000 <= nums[i] <= 1000`

> This problem is equivalent to [1991. Find the Middle Index in Array](https://leetcode.com/problems/find-the-middle-index-in-array/).
