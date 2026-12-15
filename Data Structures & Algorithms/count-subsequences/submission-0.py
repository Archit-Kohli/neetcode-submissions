from functools import cache
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        @cache
        def dfs(i,j):
            if j==len(t):
                return 1
            if i==len(s):
                return 0
            print(s[i],t[j])
            if s[i]==t[j]:
                pick = dfs(i+1,j+1)
                notpick = dfs(i+1,j)
            else:
                pick = 0
                notpick = dfs(i+1,j)
            return pick+notpick
        return dfs(0,0)