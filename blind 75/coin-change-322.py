from typing import List


class Solution:
    @staticmethod
    def climbing_stairs(coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for amt in range(1, amount + 1):
            for coin in coins:
                if amt - coin >= 0:
                    dp[amt] = min(dp[amt], 1 + dp[amt - coin])

        return dp[amount] if dp[amount] != (amount + 1) else -1


solution = Solution()
coins = [1, 2, 5]
amount = 11
print(solution.climbing_stairs(coins, amount))
