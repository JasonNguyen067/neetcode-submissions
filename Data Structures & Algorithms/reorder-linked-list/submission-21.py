# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        slow = head
        fast = head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        second = slow.next
        prev = None

        slow.next = None

        while second:
            nextNode = second.next
            second.next = prev
            prev = second
            second = nextNode

        first = head
        second = prev

        while second: # only need second to exist cuz its always gonna be shorter
            firstNext = first.next
            secondNext = second.next

            first.next = second
            second.next = firstNext

            first = firstNext
            second = secondNext