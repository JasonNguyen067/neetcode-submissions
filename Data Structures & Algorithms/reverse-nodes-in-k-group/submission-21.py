# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        beforeGroup = dummy

        while True:
            lastNode = self.kthGroup(beforeGroup, k)

            if not lastNode:
                break

            afterGroup = lastNode.next
            previousNode = lastNode

            currentNode = beforeGroup.next

            while currentNode != afterGroup:
                nextNode = currentNode.next
                currentNode.next = previousNode
                previousNode = currentNode
                currentNode = nextNode
            
            originalFirst = beforeGroup.next

            beforeGroup.next = lastNode
            beforeGroup = originalFirst

            originalFirst.next = afterGroup

        return dummy.next

    def kthGroup(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1

        return curr
        
        # How to go about solving this, set a beforegroup param
        
        # have a helper method that iterates K amount 
        # every K we reverse if not k just connect and do not reverse