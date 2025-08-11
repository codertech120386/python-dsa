from typing import List


class Solution:
    @staticmethod
    def longest_consecutive_sub_sequence(nums: List[int]) -> int:
        nums_set = set(nums)
        max_len = 0
        for num in nums:
            if (num - 1) not in nums_set:
                current_total = 0
                while num in nums_set:
                    current_total += 1
                    num += 1
                max_len = max(max_len, current_total)

        return max_len


# n = [100, 4, 200, 1, 3, 2]
n = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
print(Solution.longest_consecutive_sub_sequence(n))
