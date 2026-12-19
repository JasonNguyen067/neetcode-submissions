# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(curr):
            if not curr:
                return 0

            left = dfs(curr.left)
            if left == -1:
                return -1
            
            right = dfs(curr.right)
            if right == -1:
                return -1

            if abs(left - right) > 1:
                return -1

            return max(left, right) + 1

        return dfs(root) != -1

    # Three cases, left isnt height balanced propogate the child value up via returning -1 and the -1 checks
    # Check for the difference in height, if abs subtraction > 1 unbalanced
    # Return case, if == -1 return false if not return True so return dfs(root) != -1
    # Propogate height up aswell