from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        if len(prices) <= 1:
            return max_profit
        left, right = 0, 1

        while right < len(prices):
            if prices[right] > prices[left]:
                max_profit = max(max_profit, prices[right] - prices[left])
                right += 1
            else:
                left = right
                right += 1
        return max_profit


# n = [7, 1, 5, 3, 6, 4]
n = [7, 6, 4, 3, 1]
print(Solution().maxProfit(n))
