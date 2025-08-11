from typing import List


class Solution:
    @staticmethod
    def longest_increasing_subsequence(nums: List[int]) -> int:
        longest_subsequence_cache = [1] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    longest_subsequence_cache[i] = max(longest_subsequence_cache[i], 1 + longest_subsequence_cache[j])

        return max(longest_subsequence_cache)


n = [7, 7, 7, 7, 7, 7, 7]
print(Solution.longest_increasing_subsequence(n))
