from typing import List


class Solution:
    @staticmethod
    def partition_equal_subset_sum(nums: List[int]) -> bool:
        nums_sum = sum(nums)
        if nums_sum % 2 != 0:
            return False
        dp = set()
        dp.add(0)
        target = nums_sum / 2

        for i in range(len(nums) - 1, -1, -1):
            next_dp = dp.copy()
            for t in dp:
                next_dp.add(t + nums[i])
            dp = next_dp

        return target in dp


n = [1, 5, 11, 5]
# n = [1, 2, 3, 5]
print(Solution.partition_equal_subset_sum(n))
