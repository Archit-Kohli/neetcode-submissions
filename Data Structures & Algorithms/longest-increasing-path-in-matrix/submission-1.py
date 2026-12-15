from functools import cache
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m,n = len(matrix),len(matrix[0])

        @cache
        def dfs(i,j):
            out = 1
            if i<m-1 and matrix[i+1][j]>matrix[i][j]:
                out = max(out,1+dfs(i+1,j))
            if i>0 and matrix[i-1][j]>matrix[i][j]:
                out = max(out,1+dfs(i-1,j))
            if j<n-1 and matrix[i][j+1]>matrix[i][j]:
                out = max(out,1+dfs(i,j+1))
            if j>0 and matrix[i][j-1]>matrix[i][j]:
                out = max(out,1+dfs(i,j-1))
            return out
        
        return max(dfs(i, j) for i in range(m) for j in range(n))