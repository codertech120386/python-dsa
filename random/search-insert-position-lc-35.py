from typing import List


class Solution:
    @staticmethod
    def search_insert_position(nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2

            if target == nums[middle]:
                return middle

            if target > nums[middle]:
                left = middle + 1
            else:
                right = middle - 1

        return left


n, t = [1, 3, 5, 6], 7
print(Solution.search_insert_position(n, t))
