from typing import List


class Solution:
    def coin_change(self, coins: List[int], amount: int):
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            for coin in coins:
                if a - coin >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - coin])

        return dp[amount] if dp[amount] != (amount + 1) else -1


solution = Solution()
cns, amt = [1, 2, 5], 11
print(solution.coin_change(cns, amt))
