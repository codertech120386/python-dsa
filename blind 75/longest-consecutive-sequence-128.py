from typing import List


class Solution:
    @staticmethod
    def longest_consecutive_sequence(nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0

        for num in nums:
            if (num - 1) not in nums_set:
                length = 0
                while (num + length) in nums_set:
                    length += 1
                longest = max(longest, length)
        return longest


n = [100, 4, 200, 1, 3, 2]
print(Solution.longest_consecutive_sequence(n))
