class Solution:
    """
    Runtime: 0ms | Beats: 100.00%
    Memory: 19.12 MB | Beats: 68.88%
    Time Complexity: O(N)
    Space Complexity: O(N)
    """
    def runningSum(self, nums: list[int]) -> list[int]:
        N = len(nums)
        prefix_sum = [nums[0]]
        for i in range(1, N):
            prefix_sum.append(prefix_sum[i - 1] + nums[i])

        return prefix_sum

