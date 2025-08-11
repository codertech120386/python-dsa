from typing import List


class Solution:
    @staticmethod
    def two_sum(numbers: List[int], target: int) -> List[int]:
        pair_dict = {}

        for i, num in enumerate(numbers):
            if num in pair_dict:
                return [pair_dict[num], i + 1]
            else:
                number_required = target - num
                pair_dict[number_required] = i + 1


n, t = [-1, 0], -1
print(Solution.two_sum(n, t))
