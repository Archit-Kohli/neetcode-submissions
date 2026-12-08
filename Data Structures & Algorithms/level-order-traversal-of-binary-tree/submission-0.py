# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        out = defaultdict(list)
        def dfs(root,level):
            nonlocal out
            if not root:
                return
            out[level].append(root.val)
            dfs(root.left,level+1)
            dfs(root.right,level+1)
            return
        dfs(root,0)
        # print(out)
        return list(out.values())
        
            