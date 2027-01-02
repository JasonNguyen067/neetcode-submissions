# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.balanceChecker(root) != -1 

    def balanceChecker(self, curr):
        if not curr:
            return 0

        left = self.balanceChecker(curr.left)
        right = self.balanceChecker(curr.right)

        if left == -1 or right == -1: #idk if this is proper
            return -1

        if abs(left - right) > 1:
            return -1

        return max(left, right) + 1