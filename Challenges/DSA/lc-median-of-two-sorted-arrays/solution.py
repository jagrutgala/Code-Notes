class Solution:
    """
    Time Complexity: O(n + m) where n is the length of nums1 and m is the length of nums2. We are iterating through both arrays to merge them into a single sorted array.
    """
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        combined_sorted_arr = []
        i1 = 0
        i2 = 0
        while len(combined_sorted_arr) != len(nums1) + len(nums2):
            n1 = None
            n2 = None
            if i1 < len(nums1):
                n1 = nums1[i1]
            if i2 < len(nums2):
                n2 = nums2[i2]

            if n1 is None and n2 is None:
                break
            elif n1 is None:
                combined_sorted_arr.extend(nums2[i2:])
                break
            elif n2 is None:
                combined_sorted_arr.extend(nums1[i1:])
                break
            elif n1 <= n2:
                combined_sorted_arr.append(n1)
                i1+=1
            elif n2 < n1:
                combined_sorted_arr.append(n2)
                i2+=1
        combined_len = len(combined_sorted_arr)
        if (combined_len % 2) != 0:
            median_num_index = (combined_len+1)//2
            return combined_sorted_arr[median_num_index-1]
        else:
            median_num_index1 = (combined_len//2) - 1
            median_num_index2 = (combined_len//2)
            return (combined_sorted_arr[median_num_index1] + combined_sorted_arr[median_num_index2]) / 2

class Solution:
    """
    Time Complexity: O(n + m) where n is the length of nums1 and m is the length of nums2. We are iterating through both arrays to merge them into a single sorted array until we reach the median.
    But more optimized since we stop at median instead of merging the entire array.
    Line 9: The while loop performs a linear merge until the middle, resulting in O(m + n) time complexity.
    """
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        expected_combined_length = len(nums1) + len(nums2)
        length_required_for_median = (expected_combined_length + 1) // 2 if not self.is_even(expected_combined_length) else ((expected_combined_length + 1) // 2) + 1
        print(length_required_for_median)
        combined_sorted_arr = []
        i1 = 0
        i2 = 0
        while len(combined_sorted_arr) < length_required_for_median:
            n1 = None
            n2 = None
            if i1 < len(nums1):
                n1 = nums1[i1]
            if i2 < len(nums2):
                n2 = nums2[i2]

            if n1 is None and n2 is None:
                break
            elif n1 is None:
                combined_sorted_arr.append(n2)
                i2+=1
            elif n2 is None:
                combined_sorted_arr.append(n1)
                i1+=1
            elif n1 <= n2:
                combined_sorted_arr.append(n1)
                i1+=1
            elif n2 < n1:
                combined_sorted_arr.append(n2)
                i2+=1
        print(combined_sorted_arr)
        combined_len = len(combined_sorted_arr)
        if (expected_combined_length % 2) != 0:
            return combined_sorted_arr[-1]
        else:
            return (combined_sorted_arr[-2] + combined_sorted_arr[-1])/2

    def is_even(self, n: int) -> bool:
        return n % 2 == 0
