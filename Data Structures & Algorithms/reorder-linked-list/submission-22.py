# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # First the step is to get the halfway
        # Second step is to split
        # Third step is to reverse the 2nd split

        # Fourth step iterate fourth only caring about the 2nd split which is shorter or equal to and connect
        # One by one from first list then to the second list and iterating both forward

        slow = head
        fast = head.next # We do one node ahead for the second split to be either even or the first split one larger

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None 

        prev = None

        # Reversal process
        while second:
            nextNode = second.next 
            second.next = prev
            prev = second
            second = nextNode

        first = head
        second = prev

        # This solution works because we save both next nodes, connect first node to second node then second node
        # to the first next node and then iterate both forward
        while second:
            firstNext = first.next
            secondNext = second.next

            first.next = second
            second.next = firstNext

            first = firstNext
            second = secondNext

        # Time complexity is going to be O(N) for N node iterations
        # Space complexity is O(1) for pointers