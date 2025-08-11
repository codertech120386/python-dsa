from typing import List


class Solution:
    def search_in_rotated_sorted_array(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if target > nums[mid] or target < nums[left]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if target < nums[mid] or target > nums[right]:
                    right = mid - 1
                else:
                    left = mid + 1

        return -1


# n = [3, 4, 5, 1, 2]
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
# target = 5
# target = 3
# nums = [1]
# nums = [5, 1, 3]
# target = 0
# target = 2
# nums = [8, 9, 2, 3, 4]
# target = 9
# nums = [8, 1, 2, 3, 4, 5, 6, 7]
# target = 6

solution = Solution()
print(solution.search_in_rotated_sorted_array(nums, target))
