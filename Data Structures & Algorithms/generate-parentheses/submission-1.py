from functools import cache
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        out = []
        
        def dfs(path, open_c, close_c):
            if len(path)==2*n:
                out.append("".join(path))
            if open_c<n:
                path.append("(")
                dfs(path,open_c+1, close_c)
                path.pop()
            if close_c<open_c:
                path.append(")")
                dfs(path, open_c, close_c+1)
                path.pop()
        
        dfs([],0,0)
        return out


