class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_left = prices[0]
        max_profit = 0
        for i in range(1, len(prices)):
            if min_left >= prices[i]:
                min_left = prices[i]
                continue
            profit = prices[i] - min_left
            max_profit = max(max_profit, profit)

        return max_profit