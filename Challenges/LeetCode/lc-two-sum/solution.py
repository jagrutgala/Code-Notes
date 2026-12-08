class Solution:
    """
    Runtime: 4486ms | Beats: 5.00%
    Memory: 19.62MB | Beats: 84.88%
    Time Complexity: O(n^2)
    """
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        p1 = 0
        p2 = 0
        sum = None

        for i, v1 in enumerate(nums):
            for j, v2 in enumerate(nums):
                if (i == j): continue
                sum = v1 + v2
                if sum == target:
                    p1 = i
                    p2 = j
                    break
            if sum == target:
                break
        return [p1, p2]

class Solution:
    """
    Runtime: 6552ms | Beats: 5.00%
    Memory: 20.02MB | Beats: 66.78%
    Time Complexity: < O(n^2)
    """
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, v1 in enumerate(nums):
            newTarget = target - v1
            for j, v2 in enumerate(nums):
                if (i == j): continue
                seen[v2] = j
                if v2 == newTarget:
                    return [i, j]
                p2 = seen.get(newTarget, None)
                if p2 is not None and p2 != i:
                    return [i, p2]

class Solution:
    """
    Runtime: 1ms | Beats: 67.77%
    Memory: 20.43MB | Beats: 21.51%
    Time Complexity: 2O(n)
    """
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {v:i for i,v in  enumerate(nums)}

        for i, v1 in enumerate(nums):
            newTarget = target - v1
            p2 = seen.get(newTarget, None)
            if p2 is not None and p2 != i:
                return [i, p2]

