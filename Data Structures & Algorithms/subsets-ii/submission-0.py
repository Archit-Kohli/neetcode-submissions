class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        out = []
        n = len(nums)
        subset = defaultdict(int)
        def dfs(i):
            if i==n:
                if subset not in out:
                    out.append(subset.copy())
                return
            subset[nums[i]]+=1
            dfs(i+1)
            subset[nums[i]]-=1

            dfs(i+1)
            return

        dfs(0)
        ret = []
        for dd in out:
            res = []
            for k in dd:
                res += [k]*dd[k]
            ret.append(res)
        return ret