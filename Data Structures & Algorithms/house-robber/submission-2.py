class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n<2:
            return max(nums)
        dp = [0]*(n+1)
        dp[0] = nums[0]
        dp[1] = max(nums[0],nums[1])
        for i in range(2,n+1):
            pick = nums[i]+dp[i-2] if i!=n else dp[i-2]
            notpick = dp[i-1]
            dp[i] = max(pick,notpick)
        return dp[n]