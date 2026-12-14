from functools import cache

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        @cache
        def solve(amount,j):
            if amount==0:
                return 1
            out = 0
            for i in range(j,n):
                if coins[i]<=amount:
                    out+=solve(amount-coins[i],i)
            # print(amount,j,out)
            return out
        return solve(amount,0)