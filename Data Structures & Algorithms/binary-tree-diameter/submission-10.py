# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0

        def dfs(curr):
            if not curr:
                return 0

            nonlocal best

            left = dfs(curr.left)
            right = dfs(curr.right)

            best = max(best, left + right)

            return max(left, right) + 1

        dfs(root)
        return best

        # Time complexity is O(N)
        # Space complexity is O(N) for recursion call stack worst case H is equal to N 