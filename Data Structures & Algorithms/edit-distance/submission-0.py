from functools import cache
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        @cache
        def dfs(i,j):
            if i>=m and j>=n:
                return 0
            if i<m and j<n and word1[i]==word2[j]:
                return dfs(i+1,j+1)
            if i>=m:
                return 1+dfs(i,j+1)
            if j>=n:
                return 1+dfs(i+1,j)
            return 1+min(dfs(i+1,j),dfs(i,j+1),dfs(i+1,j+1))
        return dfs(0,0)