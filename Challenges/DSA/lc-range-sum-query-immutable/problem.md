# 303. Range Sum Query - Immutable

**Difficulty:** Easy

Given an integer array `nums`, handle multiple queries of the following type:

- Calculate the sum of the elements in `nums` between indices `left` and `right`,
  inclusive, where `left <= right`.

Implement the `NumArray` class:

```text
NumArray(int[] nums)
    Initializes the object with the integer array nums.

int sumRange(int left, int right)
    Returns the sum of nums[left] through nums[right], inclusive.
```

## Example 1

**Input:**

```text
["NumArray", "sumRange", "sumRange", "sumRange"]
[[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]]
```

**Output:**

```text
[null, 1, -1, -3]
```

**Explanation:**

```text
NumArray numArray = new NumArray([-2, 0, 3, -5, 2, -1]);
numArray.sumRange(0, 2); // returns (-2) + 0 + 3 = 1
numArray.sumRange(2, 5); // returns 3 + (-5) + 2 + (-1) = -1
numArray.sumRange(0, 5); // returns (-2) + 0 + 3 + (-5) + 2 + (-1) = -3
```

## Constraints

- `1 <= nums.length <= 10^4`
- `-10^5 <= nums[i] <= 10^5`
- `0 <= left <= right < nums.length`
- At most `10^4` calls will be made to `sumRange`.

**Problem link:** [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/)
