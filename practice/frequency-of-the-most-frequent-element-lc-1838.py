from typing import List


class Solution:
    @staticmethod
    def frequency_of_the_most_frequent_element(nums: List[int], k: int) -> int:
        l, r = 0, 0
        max_window_size = 0
        total = 0
        nums.sort()

        while r < len(nums):
            total += nums[r]
            if nums[r] * (r - l + 1) <= total + k:
                max_window_size = max(max_window_size, r - l + 1)
                r += 1
            else:
                total -= nums[l]
                l += 1
                r += 1
        return max_window_size


# n = [1, 2, 4]
# budget = 5
# n = [1, 1, 2, 1, 2, 4]
# budget = 2
# n = [3, 9, 6]
# budget = 2

print(Solution.frequency_of_the_most_frequent_element(nums=n, k=budget))
