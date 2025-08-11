from typing import List


class Solution:
    @staticmethod
    def frequency_of_most_frequent_element(nums: List[int], k: int) -> int:
        nums.sort()
        l = r = res = total = 0
        while r < len(nums):
            total += nums[r]
            while nums[r] * (r - l + 1) > total + k:
                total -= nums[l]
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res


# string, replacements = "ABAB", 2
# string, replacements = "AABABBBA", 1
n, replacements = [1, 2, 4], 5
print(Solution.frequency_of_most_frequent_element(n, replacements))
