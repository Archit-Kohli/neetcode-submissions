class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        #   . * z
        # x t t f
        # y f t f
        # z f t t

        m,n = len(s), len(p)
        dp = [[False]*(n+1) for _ in range(m+1)]
        
        dp[0][0] = True

        for j in range(2, n+1):
            if p[j-1] == '*':
                dp[0][j] = dp[0][j-2]
        
        for i in range(1,m+1):
            for j in range(1,n+1):
                s1,p1 = i-1,j-1
                if s[s1]==p[p1] or p[p1]=='.':
                    dp[i][j] = dp[i-1][j-1]
                elif p[p1]=='*':
                    dp[i][j] = dp[i][j-2]
                    if s[s1]==p[p1-1] or p[p1-1]=='.':
                        dp[i][j]=dp[i][j] or dp[i-1][j] or dp[i-1][j-1]
                
        return dp[m][n]