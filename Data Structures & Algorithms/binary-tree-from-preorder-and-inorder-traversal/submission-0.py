# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        n = len(preorder)
        hmap = {}
        for i in range(n):
            hmap[inorder[i]] = i
        i = 0
        def dfs(l,r):
            nonlocal i
            if l>=r:
                return None

            root_val = preorder[i]
            i+=1
            mid = hmap[root_val]

            root = TreeNode(root_val)
            root.left = dfs(l,mid)
            root.right = dfs(mid+1,r)

            return root

        return dfs(0,n)
