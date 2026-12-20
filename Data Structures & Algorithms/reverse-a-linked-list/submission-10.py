# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None

        while curr:
            nextVal = curr.next
            curr.next = prev
            prev = curr
            curr = nextVal

        return prev
        

    # Time complexity is O(N) for N nodes traversed
    # Space complexity is O(1) for pointers