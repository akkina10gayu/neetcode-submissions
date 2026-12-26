class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        cur_low = float("inf")
        for i in range(len(prices)):
            if prices[i] == cur_low:
                continue
            if prices[i] < cur_low:
                cur_low = prices[i]
            else:
                max_profit = max(max_profit, prices[i]-cur_low)
        return max_profit
