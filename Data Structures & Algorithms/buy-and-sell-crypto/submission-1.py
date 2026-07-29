class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low_price = float("inf")
        max_profit = 0
        for i in range(len(prices)):
            if prices[i] < low_price:
                low_price = prices[i]
            else:
                max_profit = max(max_profit, prices[i]-low_price)
        return max_profit

