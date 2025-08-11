class Solution(object):
    @staticmethod
    def two_sum_ii_input_array_is_sorted(nums, target):
        nums_hash = {}
        for i, num in enumerate(numbers):
            if target - num in nums_hash:
                return [nums_hash[target - num], i + 1]
            nums_hash[num] = i + 1


numbers = [2, 7, 11, 15]
t = 9

print(Solution.two_sum_ii_input_array_is_sorted(numbers, t))
