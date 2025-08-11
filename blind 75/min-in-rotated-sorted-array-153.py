from typing import List


class Solution:
    def min_in_rotated_sorted_array(self, nums: List[int]) -> int:
        res = nums[0]
        left, right = 0, len(nums) - 1

        while left <= right:
            if nums[left] < nums[right]:
                res = min(res, nums[left])
                break

            mid = (left + right) // 2
            res = min(res, nums[mid])

            if nums[mid] >= nums[left]:
                left = mid + 1
            else:
                right = mid - 1

        return res


n = [4, 5, 6, 7, 0, 1, 2]
# n = [3, 4, 5, 1, 2]
# n = [11, 13, 15, 17]
# n = [2, 1]

solution = Solution()
print(solution.min_in_rotated_sorted_array(n))
