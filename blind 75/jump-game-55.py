from typing import List


class Solution:
    @staticmethod
    def jump_game(nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in range(len(nums) - 1, -1, -1):
            if i + nums[i] >= goal:
                goal = i

        return True if goal == 0 else False


# n = [2, 3, 1, 1, 4]
n = [3, 2, 1, 0, 4]
print(Solution.jump_game(n))
