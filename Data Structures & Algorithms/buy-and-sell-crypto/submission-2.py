class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0, 1
        maxP = 0
        while r < len(prices):
            profit = prices[r]-prices[l]
            if profit > 0:
                maxP = max(profit,maxP)
            else:
                l = r
            r += 1
        return maxP 


























    # def maxProfit(self, prices: List[int]) -> int:
    #     if len(prices) <= 1:
    #         return 0

    #     l , r = 0, 1
    #     max_profit = 0

    #     while r < len(prices):
    #         print(f"l:{l}, r:{r}, p[l]:{prices[l]}, p[r]:{prices[r]}")
    #         profit = prices[r] - prices[l]
                
    #         if profit > 0:
    #             max_profit = max(profit, max_profit)
    #         else:
    #             l = r
    #         r += 1
    #     return max_profit 