class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        out = nums[0]
        negProduct = nums[0] if nums[0]<0 else 0
        posProduct = nums[0] if nums[0]>0 else 0
        for i in range(1,n):
            if nums[i]>0:
                posProduct = nums[i]*posProduct if posProduct!=0 else nums[i]
                negProduct = nums[i]*negProduct 
            elif nums[i]<0:
                t = posProduct
                posProduct = nums[i]*negProduct 
                negProduct = nums[i]*t if t!=0 else nums[i]
            else:
                posProduct = 0
                negProduct = 0
            out = max(out,posProduct)
        return out
        