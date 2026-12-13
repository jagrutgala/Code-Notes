# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    """
    Runtime: 11ms | Beats: 5.16%
    Memory: 18.98MB | Beats: 97.29%
    TimeComplexity: O(n + m) where n is the length of l1 and m is the length of l2
    """
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        num1_str = "0"
        num2_str = "0"
        while l1 is not None or l2 is not None:
            if l1:
                num1_str = f"{l1.val}{num1_str}"
                l1 = l1.next
            if l2:
                num2_str = f"{l2.val}{num2_str}"
                l2 = l2.next
        num1 = int(num1_str)
        num2 = int(num2_str)
        num_sum_str = f"{num1 + num2}"[::-1][1:]
        sumListHead = ListNode()
        sumListNode = sumListHead
        for i, c in enumerate(num_sum_str):
            if i != 0:
                sumListNode.next = ListNode()
                sumListNode = sumListNode.next
            sumListNode.val = int(c)
        return sumListHead
