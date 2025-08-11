from typing import List


class Solution(object):
    @staticmethod
    def binary_search(nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + ((right - left) // 2)
            if target == nums[mid]:
                return mid
            elif target > nums[mid]:
                left = mid + 1
            else:
                right = mid - 1
        return -1


n = [-1, 0, 3, 5, 9, 12]
# tgt = 9
tgt = 2
print(Solution.binary_search(n, tgt))
