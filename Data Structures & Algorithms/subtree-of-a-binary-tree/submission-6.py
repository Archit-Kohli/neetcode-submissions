# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(x,y):
            return (not x and not y) or (x and y and x.val == y.val and isSameTree(x.left,y.left) and isSameTree(x.right,y.right))
        
        def dfs(root,subRoot):
            if not root and not subRoot:
                return True
            if subRoot and not root:
                return False
            return isSameTree(root,subRoot) or dfs(root.left,subRoot) or dfs(root.right,subRoot)

        out = dfs(root,subRoot)
        return True if out else False
