class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        if len(nums)==1:
            return nums[0]
        if len(nums)==2:
            return max(nums[0],nums[1])
        def ans(nums):
            n = len(nums)
            if n<2:
                return max(nums)
            dp = [0]*(n+1)
            dp[0] = nums[0]
            dp[1] = max(nums[0],nums[1])
            for i in range(2,n+1):
                pick = dp[i-2]+nums[i] if i!=n else dp[i-2]
                notpick = dp[i-1]
                dp[i] = max(pick,notpick)
            return dp[n]
        a1 = ans(nums[:-1])
        a2 = ans(nums[1:])
        return max(a1,a2)