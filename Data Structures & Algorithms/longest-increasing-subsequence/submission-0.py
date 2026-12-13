class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = {}
        def dfs(i, cur):
            if (i,cur) in dp:
                return dp[(i,cur)]
            if i==n:
                return 0
            if nums[i]>cur:
                pick = 1+dfs(i+1,nums[i])
                notpick = dfs(i+1,cur)
            else:
                pick = 0
                notpick = dfs(i+1,cur)
            out = max(pick,notpick)
            dp[(i,cur)]=out
            return out
        
        return dfs(0,-1001)