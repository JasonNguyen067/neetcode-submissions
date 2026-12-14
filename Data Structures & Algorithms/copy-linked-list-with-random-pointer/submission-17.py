"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldToNew = {None: None}
        # This is so when the next or random pointer of the original linked list is linked to None
        # We are able to link it to none aswell without a key error because we are accessing with something
        # That doesn't exist

        curr = head
        while curr:
            oldToNew[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:
            copy = oldToNew[curr]
            copy.next = oldToNew[curr.next]
            copy.random = oldToNew[curr.random]
            curr = curr.next

        return oldToNew[head]

        # Time complexity is O(N) for two linked list passes
        # Space complexity is O(N) for N nodes created and N links for next and random and two N iterations