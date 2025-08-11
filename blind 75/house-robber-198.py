from typing import List


class Solution:
    @staticmethod
    def house_robber(nums: List[int]) -> int:
        rob1, rob2 = 0, 0

        for num in nums:
            temp = max(num + rob1, rob2)
            rob1 = rob2
            rob2 = temp

        return rob2


n = [1, 2, 3, 1]
print(Solution.house_robber(n))
