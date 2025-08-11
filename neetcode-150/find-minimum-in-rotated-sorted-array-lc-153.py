from typing import List


class Solution(object):
    @staticmethod
    def find_minimum_in_rotated_sorted_array(nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        result = max(nums)

        while left <= right:
            if nums[left] < nums[right]:
                result = min(result, nums[left])
                break

            mid = (left + right) // 2
            result = min(result, nums[mid])

            if nums[mid] >= nums[left]:
                left = mid + 1
            else:
                right = mid - 1

        return result


p = [3, 4, 5, 1, 2]
print(Solution.find_minimum_in_rotated_sorted_array(p))
