# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # Edge cases to think about, the linked list only having one node how does our unlinking logic work
        # The second edge case to think about is when fast and slow iterates N nodes away to delete the first node
        # Also think about how the unlinking mechanism works

        dummy = ListNode(0, head)
        slow = dummy
        fast = dummy

        for _ in range(n + 1):
            fast = fast.next

        while fast:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        
        return dummy.next

        # Time complexity is O(N)
        # Space complexity is O(1)
        