from typing import List


class Solution:
    def max_profit(self, prices: List[int]) -> int:
        left, right = 0, 1
        profit = 0
        while right < len(prices):
            if prices[right] > prices[left]:
                profit = max(profit, prices[right] - prices[left])
            else:
                left = right
            right += 1

        return profit


# p = [7, 1, 5, 3, 6, 4]
p = [7, 6, 4, 3, 1]
solution = Solution()
print(solution.max_profit(p))
