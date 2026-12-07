# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        cur = root
        def invert(cur):
            if not cur:
                return
            left = cur.left
            right = cur.right
            cur.left = right
            cur.right = left
            invert(cur.left)
            invert(cur.right)
        invert(cur)
        return root