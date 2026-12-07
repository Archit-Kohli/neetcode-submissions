class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        flag = True
        
        def height(root):
            nonlocal flag
            if not root or not flag:
                return 0
            
            hleft = height(root.left)
            if not flag:
                return 0
                
            hright = height(root.right)
            if abs(hleft - hright) > 1:
                flag = False
                return 0
                
            return 1 + max(hleft, hright)
            
        height(root)
        return flag