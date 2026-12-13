# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next


        # Get the second half and then break the link
        secondhalf = slow.next
        slow.next = None

        # Just check secondhalf, because once we move ptr forward
        # the thing will not be able to check
        prev = None

        while secondhalf:
            nextVal = secondhalf.next
            secondhalf.next = prev
            prev = secondhalf
            secondhalf = nextVal

        first = head
        second = prev
   
        # Why while second?
        while first and second:
            firstNext = first.next
            secondNext = second.next

            first.next = second
            second.next = firstNext # need to learn explanation for this

            first = firstNext
            second = secondNext
