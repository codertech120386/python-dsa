from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # result = 0
        # if len(prices) <= 1:
        #     return result
        # left, right = 0, 1
        #
        # while right < len(prices):
        #     if prices[left] < prices[right]:
        #         if right < len(prices) - 1:
        #             if prices[right] > prices[right + 1]:
        #                 result += prices[right] - prices[left]
        #                 left = right + 1
        #                 right = left + 1
        #             else:
        #                 result += prices[right] - prices[left]
        #                 left = right
        #                 right = left + 1
        #         else:
        #             result += prices[right] - prices[left]
        #             right += 1
        #     else:
        #         left = right
        #         right += 1
        #
        # return result

        result = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                result += prices[i] - prices[i - 1]

        return result


# n = [7, 1, 5, 3, 6, 4]
# n = [1, 2, 3, 4, 5]
# n = [7, 6, 4, 3, 1]
print(Solution().maxProfit(n))
