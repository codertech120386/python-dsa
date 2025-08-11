from typing import List


class Solution:
    @staticmethod
    def best_time_to_buy_sell_stock(prices: List[int]) -> int:
        len_prices = len(prices)
        if len_prices < 2:
            return 0

        left, right = 0, 1
        max_profit = 0

        while right < len_prices:
            if prices[right] < prices[left]:
                left = right
                right += 1
                continue

            max_profit = max(max_profit, (prices[right] - prices[left]))
            right += 1

        return max_profit


n = [7, 1, 5, 3, 6, 4]
print(Solution.best_time_to_buy_sell_stock(n))
