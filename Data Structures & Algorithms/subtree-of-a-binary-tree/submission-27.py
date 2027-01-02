# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:            # if its not the root then pass a False but this means we are all the way at the bottom
            return False            # of the recursive stack and theres been no matches thus far

        if self.isSametree(root, subRoot): # Comparison if true return true, else go further in recursive dfs
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot) # deeper recursion stack


    def isSametree(self, p, q):
        if not p and not q:
            return True

        if not p or not q:
            return False

        if p.val != q.val:
            return False

        return self.isSametree(p.left, q.left) and self.isSametree(p.right, q.right)