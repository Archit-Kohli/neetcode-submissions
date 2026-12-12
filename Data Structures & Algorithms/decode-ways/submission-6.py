class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0]*(n+1)
        if s[0]=="0":
            return 0
        dp[0]= 1
        for i in range(1,n):
            if s[i]=="0":
                if 0<int(s[i-1])<3:
                    dp[i]=dp[i-2] if i>1 else 1
                else:
                    return 0
            elif int(s[i])<7:
                if s[i-1]=="0":
                    dp[i]=dp[i-1]
                elif int(s[i-1])<3:
                    dp[i]=dp[i-2]+dp[i-1] if i>1 else dp[i-1]+1
                else:
                    dp[i]=dp[i-1]
            else:
                if int(s[i-1])==1:
                    dp[i]=dp[i-2]+dp[i-1] if i>1 else dp[i-1]+1
                else:
                    dp[i]=dp[i-1]
        print(dp)
        return dp[n-1]