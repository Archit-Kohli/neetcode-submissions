from functools import cache
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)
        n = len(s3)
        @cache
        def dfs(i1,i2):
            if i1+i2>=n and i1>=n1 and i2>=n2:
                return True
            if i1+i2>=n:
                return False
            out = False
            if i1<n1 and s1[i1]==s3[i1+i2]:
                out = out or dfs(i1+1,i2)
            if i2<n2 and s2[i2]==s3[i1+i2]:
                out = out or dfs(i1,i2+1)
            return out
        return dfs(0,0)