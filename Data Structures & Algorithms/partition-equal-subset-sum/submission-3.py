class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2!=0:
            return False
        n = len(nums)
        half = sum(nums)//2
        dp = {}
        def dfs(i,curSum):
            if(i,curSum) in dp:
                return dp[(i,curSum)]
            if i==n:
                return False
            if curSum+nums[i]==half:
                return True
            if curSum+nums[i]<half:
                pick = dfs(i+1,curSum+nums[i])
                notpick = dfs(i+1,curSum)
            else:
                pick = False
                notpick = dfs(i+1,curSum)
            out = pick or notpick
            dp[(i,curSum)] = out
            return out
        return dfs(0,0)