from typing import List


class Solution:
    @staticmethod
    def search_in_rotated_sorted_array(nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2

            if target == nums[middle]:
                return middle

            # left portion
            if nums[left] <= nums[middle]:
                if target > nums[middle] or target < nums[left]:
                    left = middle + 1
                else:
                    right = middle - 1

            # right portion
            else:
                if target < nums[middle] or target > nums[right]:
                    right = middle - 1
                else:
                    left = middle + 1

        return -1


n, t = [4, 5, 6, 7, 8, 1, 2, 3], 8
print(Solution.search_in_rotated_sorted_array(n, t))
