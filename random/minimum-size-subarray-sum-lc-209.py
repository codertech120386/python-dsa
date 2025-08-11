from typing import List


class Solution:
    @staticmethod
    def minimum_size_subarray_sum(target: int, nums: List[int]) -> int:
        min_length = float("inf")
        left = right = 0
        temp_sum = 0

        while right < len(nums):
            temp_sum += nums[right]
            if temp_sum > target:
                while temp_sum > target:
                    temp_sum -= nums[left]
                    left += 1
                    if temp_sum == target:
                        min_length = min(min_length, right - left + 1)
            right += 1

        return min_length if min_length != float("inf") else 0


# string1, string2 = "ab", "eiodbaooo"
# string1, string2 = "ab", "eidboaooo"
t, n = 7, [2, 3, 1, 2, 4, 3]
# t, n = 11, [1, 2, 3, 4, 5]
print(Solution.minimum_size_subarray_sum(t, n))
