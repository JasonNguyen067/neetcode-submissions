# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # DFS solution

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

        # Time complexity is O(N) for N nodes iterated through
        # Space complexity is O(N) for worst case the recursive stack is N when tree is skewed and H = N