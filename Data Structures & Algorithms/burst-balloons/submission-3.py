from functools import cache
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        arr = [1]+nums+[1]
        n = len(arr)
        dp = [[0]*n for _ in range(n)]
        
        for length in range(2,n):
            for left in range(n-length):
                right = left+length
                best = 0
                for k in range(left+1,right):
                    coins = arr[left]*arr[k]*arr[right]
                    best = max(best, dp[left][k]+coins+dp[k][right])
                dp[left][right] = best
        return dp[0][n-1]