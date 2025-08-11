from typing import List


class Solution:
    @staticmethod
    def find_first_and_last_position_of_element_in_sorted_array(nums: List[int], target: int) -> List[int]:
        left = Solution.binary_search(nums, target, True)
        right = Solution.binary_search(nums, target, False)
        return [left, right]

    @staticmethod
    def binary_search(nums, target, left_bias):
        left, right = 0, len(nums) - 1
        i = -1
        while left <= right:
            middle = (left + right) // 2
            if target < nums[middle]:
                right = middle - 1
            elif target > nums[middle]:
                left = middle + 1
            else:
                i = middle
                if left_bias:
                    right = middle - 1
                else:
                    left = middle + 1
        return i


n, t = [5, 7, 7, 8, 8, 10], 8
print(Solution.find_first_and_last_position_of_element_in_sorted_array(n, t))
