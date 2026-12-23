class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        out = []
        permutation = []
        seen = set()
        n = len(nums)
        
        def dfs(c):
            if c==n:
                out.append(permutation.copy())
                return
            for i in range(n):
                if i not in seen:
                    seen.add(i)
                    permutation.append(nums[i])
                    dfs(c+1)
                    permutation.pop()
                    seen.remove(i)
            return
            
        dfs(0)
        return out