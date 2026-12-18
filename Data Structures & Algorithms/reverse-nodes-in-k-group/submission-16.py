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
            lastNode = self.getKth(beforeGroup, k)

            if not lastNode:
                break
            
            afterGroup = lastNode.next

            previousNode = afterGroup
            currentNode = beforeGroup.next

            while currentNode != afterGroup:
                nextNode = currentNode.next
                currentNode.next = previousNode
                previousNode = currentNode
                currentNode = nextNode

            originalFirst = beforeGroup.next
            beforeGroup.next = lastNode # Connect the beforeGroup to node 3 
            beforeGroup = originalFirst

        return dummy.next

    def getKth(self, currentNode, k):
        while currentNode and k:
            currentNode = currentNode.next
            k -= 1

        return currentNode