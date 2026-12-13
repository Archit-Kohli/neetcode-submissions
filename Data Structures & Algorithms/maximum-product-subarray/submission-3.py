class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # 0 2 4 0 -8 2 6
        # 0 2 8 8 -8 -16 96
        
        # -1 2 4 -6
        # -2 2| -8 8


        # -1 2 -8
        # 2 16
        
        n = len(nums)
        out = nums[0]
        negProduct = nums[0] if nums[0]<0 else 0
        posProduct = nums[0] if nums[0]>0 else 0
        for i in range(1,n):
            # print(posProduct,negProduct)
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
            # print(posProduct,negProduct)
            out = max(out,posProduct)
        return out
        