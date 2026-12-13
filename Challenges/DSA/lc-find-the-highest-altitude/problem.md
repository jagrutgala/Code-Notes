# 1732. Find the Highest Altitude

**Difficulty:** Easy

A biker is going on a road trip consisting of `n + 1` points at different
altitudes. The biker starts at point `0`, whose altitude is `0`.

You are given an integer array `gain` of length `n`, where `gain[i]` is the net
altitude change between points `i` and `i + 1`. Return the highest altitude
reached.

## Example 1

**Input:** `gain = [-5,1,5,0,-7]`

**Output:** `1`

**Explanation:** The altitudes are `[0,-5,-4,1,1,-6]`. The highest altitude is
`1`.

## Example 2

**Input:** `gain = [-4,-3,-2,-1,4,3,2]`

**Output:** `0`

**Explanation:** The altitudes are `[0,-4,-7,-9,-10,-6,-3,-1]`. The highest
altitude is `0`.

## Constraints

- `n == gain.length`
- `1 <= n <= 100`
- `-100 <= gain[i] <= 100`

**Problem link:** [Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude/)
