from functools import cache
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        @cache
        def dfs(i,target):
            if i==n and target==0:
                return 1
            if i==n and target!=0:
                return 0
            return dfs(i+1,target-nums[i]) + dfs(i+1,target+nums[i])
        return dfs(0,target)