from typing import List


class Solution:
    @staticmethod
    def max_sub_array(nums: List[int]) -> int:
        max_sub = nums[0]
        current_sum = 0

        for num in nums:
            if current_sum < 0:
                current_sum = 0
            current_sum += num
            max_sub = max(max_sub, current_sum)

        return max_sub


n = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(Solution.max_sub_array(n))
