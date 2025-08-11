from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        nums_set = set(nums)

        for num in nums_set:
            prev_char = num - 1
            if prev_char not in nums_set:
                length = 0
                while (num + length) in nums_set:
                    length += 1
                max_length = max(max_length, length)
        return max_length


solution = Solution()
# b = [100, 4, 200, 1, 3, 2]
# b = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
b = [1, 0, 1, 2]
print(solution.longestConsecutive(b))
