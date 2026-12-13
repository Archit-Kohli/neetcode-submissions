class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False]*(n+1)
        dp[0] = True
        st = ''
        for i in range(1,n+1):
            st += s[i-1]
            for word in wordDict:
                if i>=len(word) and s[i-len(word):i]==word:
                    dp[i]=dp[i-len(word)] or dp[i]
            # print(st,dp)
        return dp[n]

# aaaaaaa
# aaa aaaa
