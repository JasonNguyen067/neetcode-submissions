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

        # For this solution we have to make a carry node 
        # The valid conditions are as follows, when we can iterate forward with l1 or l2 or carry 
        # The reason why we don't need to be inclusive of both L1 and L2 is because you can calculate either with 
        # Carry for the next node or be able to add it with carry

        while l1 or l2 or carry:
            l1Val = l1.val if l1 else 0
            l2Val = l2.val if l2 else 0 

            total = l1Val + l2Val + carry
            digit = total % 10
            carry = total // 10 

            curr.next = ListNode(digit)

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next 

            curr = curr.next

        return dummy.next

        # Time complexity is O(N) for N nodes iterated through 
        # Space complexity is O(1) for 1 node creation and the pointers