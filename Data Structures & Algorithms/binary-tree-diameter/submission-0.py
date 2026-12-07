# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:   
        out = 0
        def maxDepth(cur):
            nonlocal out
            if not cur:
                return 0
            ldepth = 1+maxDepth(cur.left) if cur.left else 0
            rdepth = 1+maxDepth(cur.right) if cur.right else 0
            out = max(out,ldepth+rdepth)
            return max(ldepth,rdepth)
        maxDepth(root)
        return out