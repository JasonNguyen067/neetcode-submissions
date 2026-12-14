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
        # Edge case for the none why is it needed?
        oldToNew = {None:None}

        # A next or random pointer may be none, so link it to None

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

        # Time complexity is O(N) for N nodes traversal
        # Space complexity is O(N) and N nodes stored with also the linkage 