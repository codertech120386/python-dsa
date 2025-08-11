from typing import List


class Solution(object):
    @staticmethod
    def best_time_to_buy_and_sell_stock(prices: List[int]) -> int:
        max_profit = 0
        left, right = 0, 1

        while right < len(prices):
            if prices[right] < prices[left]:
                left = right
                right += 1
                continue

            max_profit = max(max_profit, prices[right] - prices[left])
            right += 1

        return max_profit


# p = [7, 1, 5, 3, 6, 4]
# p = [7, 6, 4, 3, 1]
# p = [2, 1, 2, 1, 0, 1, 2]
p = [1, 2, 4, 2, 5, 7, 2, 4, 9, 5, 9]

print(Solution.best_time_to_buy_and_sell_stock(p))
