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

        # Time complexity is O(N)
        # Space complexity O(N)

        # This problem consists of you saving the next node val, 
        # linking the current node to the previous one 
        # then moving up the previous reference up to the current node
        # and then moving the curr node which we are linking and iterating to the next saved value nextVal

        # The while loop checks for attribute error, because we don't want to access a none node