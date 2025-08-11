from typing import List


class Solution:
    @staticmethod
    def two_sum(nums: List[int], target: int) -> List[int]:
        prev_map = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in prev_map:
                return [prev_map[diff], i]
            else:
                prev_map[n] = i


nums = [3, 2, 4]
target = 6
solution = Solution()
print(solution.two_sum(nums, target))
