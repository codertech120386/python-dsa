from typing import List


class Solution:
    @staticmethod
    def house_robber_2(nums: List[int]) -> int:
        def helper(numbers):
            rob1, rob2 = 0, 0
            for num in numbers:
                new_rob = max(num + rob1, rob2)
                rob1 = rob2
                rob2 = new_rob
            return rob2

        return max(nums[0], helper(nums[1:]), helper(nums[:-1]))


n = [2, 3, 2]
print(Solution.house_robber_2(n))
