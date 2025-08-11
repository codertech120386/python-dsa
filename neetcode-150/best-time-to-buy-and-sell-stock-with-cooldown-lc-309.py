from typing import List


class Solution:
    @staticmethod
    def best_time_to_buy_and_sell_stock_with_cooldown(prices: List[int]) -> int:
        dp = {}

        def dfs(i, buying):
            if i >= len(prices):
                return 0
            if (i, buying) in dp:
                return dp[(i, buying)]

            cooldown = dfs(i + 1, buying)
            if buying:
                buy = dfs(i + 1, not buying) - prices[i]
                dp[(i, buying)] = max(buy, cooldown)
            else:
                sell = dfs(i + 2, not buying) + prices[i]
                dp[(i, buying)] = max(sell, cooldown)

            return dp[(i, buying)]

        return dfs(0, True)


p = [1, 2, 3, 0, 2]
print(Solution.best_time_to_buy_and_sell_stock_with_cooldown(p))
