from functools import cache
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1]+nums+[1]
        @cache
        def dfs(arr):
            n = len(arr)
            if n==2:
                return 0
            out = 0
            for i in range(1,n-1):
                pop_val = arr[i-1]*arr[i]*arr[i+1]
                future_val = dfs(arr[:i]+arr[i+1:])
                out = max(out,pop_val+future_val)
            return out
        
        return dfs(tuple(nums))