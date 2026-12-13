# 1. Two Sum

**Difficulty:** Easy

Given an array of integers `nums` and an integer `target`, return the indices of the
two numbers whose sum equals `target`.

You may assume that each input has exactly one solution, and you may not use the
same element twice.

You can return the answer in any order.

## Example 1

**Input:** `nums = [2,7,11,15], target = 9`

**Output:** `[0,1]`

**Explanation:** `nums[0] + nums[1] == 9`, so `[0,1]` is returned.

## Example 2

**Input:** `nums = [3,2,4], target = 6`

**Output:** `[1,2]`

**Explanation:** `nums[1] + nums[2] == 6`, so `[1,2]` is returned.

## Example 3

**Input:** `nums = [3,3], target = 6`

**Output:** `[0,1]`

**Explanation:** `nums[0] + nums[1] == 6`, so `[0,1]` is returned.

## Constraints

- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Only one valid answer exists.
