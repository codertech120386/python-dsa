class Solution(object):
    @staticmethod
    def longest_consecutive_sequence(nums):
        nums_set = set(nums)
        longest = 0

        for i, num in enumerate(nums):
            prev_number = num - 1
            if prev_number not in nums_set:
                length = 0
                while (num + length) in nums_set:
                    length += 1
                longest = max(longest, length)

        return longest


nums = [100, 4, 200, 1, 3, 2]

print(Solution.longest_consecutive_sequence(nums))
