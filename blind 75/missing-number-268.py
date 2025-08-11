from typing import List


class Solution:
    @staticmethod
    def missing_number(nums: List[int]) -> int:
        # sorted_nums = sorted(nums)
        # for i, num in enumerate(sorted_nums):
        #     if num != i:
        #         return i
        # return len(nums)

        # O(1) space complexity
        missing_number = len(nums)

        for i in range(len(nums)):
            missing_number += i - nums[i]

        return missing_number


# n = [3, 0, 1]
# n = [0, 1]
n = [9, 6, 4, 2, 3, 5, 7, 0, 1]
print(Solution.missing_number(n))
