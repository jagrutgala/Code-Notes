class Solution:
    """
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    def findEquilibrium(self, arr):
        prefix_sum = [arr[0]]
        for i in range(1, len(arr)):
            prefix_sum.append(prefix_sum[i - 1] + arr[i])

        for i, n in enumerate(arr):
            left = 0
            right = 0
            if i == 0:
                right = prefix_sum[i]
            else:
                left = prefix_sum[i - 1]
                right = prefix_sum[-1] - prefix_sum[i]

            if left == right:
                return i
        return -1

