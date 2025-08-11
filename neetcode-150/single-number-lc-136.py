from typing import List


class Solution:
    @staticmethod
    def single_number(nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        nums.sort()

        i = 0
        while i < len(nums):
            if i + 1 < len(nums):
                if nums[i] != nums[i + 1]:
                    return nums[i]
                else:
                    i += 1
            elif i + 1 >= len(nums):
                return nums[i]
            else:
                i += 1
            i += 1


# n1 = [2, 2, 1]
n1 = [1]
print(Solution.single_number(n1))
