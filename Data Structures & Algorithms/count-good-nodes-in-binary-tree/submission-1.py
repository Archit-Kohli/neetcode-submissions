# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        if not root:
            return 0
        def dfs(root, mx):
            if not root:
                return 0
            if root.val>=mx:
                res=1
            else:
                res=0
            res+=dfs(root.left,max(mx,root.val))
            res+=dfs(root.right,max(mx,root.val))
            return res
        count = dfs(root,root.val)
        return count