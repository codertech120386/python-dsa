from typing import List


class Solution:
    @staticmethod
    def missing_number(nums: List[int]) -> int:
        nums.sort()

        for i in range(len(nums)):
            if i != nums[i]:
                return i

        return len(nums)


# n1 = [3, 0, 1]
# n1 = [0, 1]
n1 = [9, 6, 4, 2, 3, 5, 7, 0, 1]
print(Solution.missing_number(n1))
