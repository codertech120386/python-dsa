from typing import List


class Solution:
    @staticmethod
    def jump_game(nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in range(len(nums) - 1, -1, -1):
            if i + nums[i] >= goal:
                goal = i

        return goal == 0


numbers = [2, 3, 1, 1, 4]
# numbers = [3, 2, 1, 0, 4]
print(Solution.jump_game(numbers))
