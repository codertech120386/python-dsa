from typing import List


class Solution:
    @staticmethod
    def length_of_lis(nums: List[int]) -> int:
        LIS = [1] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    LIS[i] = max(LIS[i], 1 + LIS[j])

        return max(LIS)


n = [10, 9, 2, 5, 3, 7, 101, 18]
print(Solution.length_of_lis(n))
