# 2. Add Two Numbers

**Difficulty:** Medium

You are given two non-empty linked lists representing two non-negative integers.
The digits are stored in reverse order, and each node contains a single digit.
Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zeros, except the
number `0` itself.

## Example 1

**Input:** `l1 = [2,4,3], l2 = [5,6,4]`

**Output:** `[7,0,8]`

**Explanation:** `342 + 465 = 807`.

The digits are stored in reverse order, so each list starts with the ones digit:

```text
l1: 2 -> 4 -> 3 -> null  (represents 342)
l2: 5 -> 6 -> 4 -> null  (represents 465)
                         342 + 465 = 807
sum: 7 -> 0 -> 8 -> null (represents 807)
```

## Example 2

**Input:** `l1 = [0], l2 = [0]`

**Output:** `[0]`

## Example 3

**Input:** `l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]`

**Output:** `[8,9,9,9,0,0,0,1]`

## Constraints

- The number of nodes in each linked list is in the range `[1, 100]`.
- `0 <= Node.val <= 9`
- It is guaranteed that each list represents a number without leading zeros.
