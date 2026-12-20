# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow = dummy

        fast = head

        for _ in range(n):
            fast = fast.next

        while fast:
            slow = slow.next
            fast = fast.next


        # cuz 1 and 4
        # then 2 and None and next while loop unavailable
        slow.next = slow.next.next

        return dummy.next

        # Time complexity is O(N)
        # Space complexity is O(1)
        

    # Use fast as the spacer, have adummy node to start n distance away from fast while u iterate fast N iterations