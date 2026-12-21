class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        n = len(nums)
        subset = []
        def dfs(i,target):
            if target==0:
                res.append(subset.copy())
                return
            if i>=n or target<0:
                return
            # include i and search with i possible again
            subset.append(nums[i])
            dfs(i,target-nums[i])
            subset.pop()

            # don't include i and search with i not possible again
            dfs(i+1,target)
        
        dfs(0,target)
        return res