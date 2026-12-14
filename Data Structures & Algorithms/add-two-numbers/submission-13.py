# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            l1val = l1.val if l1 else 0
            l2val = l2.val if l2 else 0

            total = l1val + l2val + carry

            digit = total % 10
            carry = total // 10

            # This soluton works becasue it recalculates total so if l1val or l2val doesn't exist
            # on the last iteration then it does the floor division of total // 10

            curr.next = ListNode(digit)

            curr = curr.next

            if l1:
                l1 = l1.next
            
            if l2:
                l2 = l2.next

        return dummy.next
