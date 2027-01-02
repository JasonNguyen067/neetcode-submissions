# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # Iterative solution for LCA 

        # So if both are smaller on the left side go a step deeper into root.left
        # If both are larger on the right side go a step bigger on root.right
        # Else you are at the LCA 

        # All nodes are unique

        while root:
            if p.val < root.val and q.val < root.val:
                root = root.left

            elif p.val > root.val and q.val > root.val:
                root = root.right

            else:
                return root

        # Time complexity is O(LOG(N)) For the search space halving each time
        # Space complexity is O(1) theres no recursive stack just a iteration deeper into the tree
            