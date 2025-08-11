from typing import List


class Solution:
    @staticmethod
    def two_sum(nums: List[int], target: int) -> List[int]:
        pair_dict = {}

        for i, num in enumerate(nums):
            if num in pair_dict:
                return [pair_dict[num], i]
            else:
                number_required = target - num
                pair_dict[number_required] = i


n, t = [3, 2, 4], 6
print(Solution.two_sum(n, t))
