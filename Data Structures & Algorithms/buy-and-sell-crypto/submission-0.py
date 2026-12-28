class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_sell = prices[-1]
        max_profit = 0

        for i in range(len(prices)-2,-1,-1):
            profit = max_sell - prices[i]
            if profit > max_profit:
                max_profit = profit
            if prices[i] > max_sell:
                max_sell = prices[i]
        return max_profit