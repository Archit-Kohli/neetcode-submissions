from functools import cache

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        @cache
        def solve(day,canBuy):
            if day>=n:
                return 0
            if canBuy:
                buy = -prices[day] + solve(day+1,False)
                wait = solve(day+1,True)
                return max(buy,wait)
            else:
                sell = prices[day] + solve(day+2,True)
                notsell = solve(day+1,False)
                return max(sell,notsell)
        return solve(0,True)